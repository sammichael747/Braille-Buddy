import { formatDate, openDatabases, sendEmailNotification } from '../utils/commonUtils.js';
import { emailTransporter, firebaseConnect, sqlConnect } from '../utils/connectionUtils.js';
import { QUERIES, crudQuery, selectQuery } from '../utils/queryUtils.js';

export class AccountService {

    db;             // SQLite Database
    fb;             // Firebase Real Time Database
    fbApp;          // Firebase App
    regex;          // Basic password and email regex
    transporter;    // Email transporter
    serviceEmail;   // Email used to send notifications

    constructor() {
        this.db = sqlConnect();
        const emailConn = emailTransporter();
        const firebaseConn = firebaseConnect();
        this.fb = firebaseConn.db;
        this.fbApp = firebaseConn.app;
        this.regex = {
            email: /^([a-z\d\.-]+)@([a-z\d-]+\.)+[a-z]{2,}$/i,
            password: /^([\w\S]{8,24})/,
        };
        this.serviceEmail = emailConn.serviceEmail;
        this.transporter = emailConn.transporter;
    }

    // Function that creates a user and stores information into cloud real time database and SQL database
    async createUser(email, password) {
        // Standard response message
        let result = { status: false, message: ''};
        // Ensure database and firebase are open to update and insert values
        openDatabases(this.db, this.fb, this.fbApp);
        // Check if email and password complies with regex
        if (!this.regex.email.test(email)) {
            result.message = 'Invalid email';
            console.error(`[ACCOUNT CREATE USER SERVICE]: ${result.message}`);
            return result;
        }
        else if (!this.regex.password.test(password)) {
            result.message = 'Invalid password';
            console.error(`[ACCOUNT CREATE USER SERVICE]: ${result.message}`);
            return result;
        }
        try {
            // Find row with email in SQL table and if email key exists in real time database
            const sqliteRow = await this.findUserInDB(email);
            const firebaseEmailExists = await this.findUserInFirebase(email);
            // If both do not exist, create new user
            if (!sqliteRow && !firebaseEmailExists) {
                const firebaseResult = await this.addNewAccountToFirebase(email, password);
                // If storing in firebase failed, return before values are stored in SQL database
                if (!firebaseResult.status) {
                    return firebaseResult;
                } else {
                    // Store in SQL database
                    result = await this.addAccountToDatabase(email, password);
                    const subject = 'BrailleBuddy Account Created';
                    const message = 'Your account has been created successfully.\n\nThank you for registering with BrailleBuddy.\n\nWe hope you enjoy using our device!';
                    // Send email notification to user
                    await sendEmailNotification(this.transporter, this.serviceEmail, email, subject, message);
                    console.log(`[ACCOUNT CREATE USER SERVICE]: ${result.message}`)
                }
            } else {
                result.message = 'Email is in use';
                console.error(`[ACCOUNT CREATE USER SERVICE]: ${result.message}`);
            }
        } catch (err) {
            message = `There was an error when creating the user: ${err}`;
            result = { status: false, message: message };
            console.error(`[ACCOUNT CREATE USER SERVICE]: ${message}`);
        }
        return result;
    }

    // Function that allows users to login into the BrailleBuddy system
    async login(email, password) {
        // Standard response message
        let result = { status: false, message: '' };
        // Ensure database and firebase are open to update and insert values
        openDatabases(this.db, this.fb, this.fbApp);
        try {
            // Check if email and password pair match up in SQL
            const isSQLValid = await this.isSQLPasswordValid(email, password);
            // If valid, update firebase entry and SQL entry with current time as login time
            // There will never be a situation where email is in SQL and not in firebase
            if (isSQLValid) {
                await this.updateLastLoginFirebase(email);
                await this.updateLastLoginSQL(email);
                result = { status: true, message: 'User has successfully logged in' };
            }
            // Check if email and password pair match up in firebase
            const isFirebaseValid = await this.isFirebasePasswordValid(email, password);
            // If valid, load account onto local SQL database and update last login times
            if (!isSQLValid && isFirebaseValid) {
                await this.updateLastLoginFirebase(email);
                await this.loadFirebaseAccountToSQL(email);
                result = { status: true, message: 'User has successfully logged in' };
            }
            // Send email notification to user
            if (result.status) {
                const subject = 'BrailleBuddy Account Login';
                const message = 'Your account has been logged into.\n\nIf this was not you, please contact us immediately.';
                // Send email notification to user
                await sendEmailNotification(this.transporter, this.serviceEmail, email, subject, message);
                console.log('[ACCOUNT LOGIN SERVICE]: User has successfully logged in');
            } else {
                result.message = 'Email or password is invalid';
                console.error(`[ACCOUNT LOGIN SERVICE]: ${result.message}`);
            }
        } catch (err) {
            result.message = `There was an error when logging in: ${err}`;
            result.status = false;
            console.error(`[ACCOUNT LOGIN SERVICE]: ${result.message}`);
        }
        return result;
    }

    // Function that allows users to change password
    // Will only be possible if user is logged in
    async changePassword(email, password, newPassword) {
        // Standard response message
        let result = { status: false, message: '' };
        // Ensure database and firebase are open to update and insert values
        openDatabases(this.db, this.fb, this.fbApp);
        // Check if new password complies with regex
        if (!this.regex.password.test(newPassword)) {
            result.message = 'Invalid password';
            console.error(`[ACCOUNT CHANGE PASSWORD SERVICE]: ${result.message}`);
            return result;
        }
        // Check if new password and old password are the same
        if (newPassword == password) {
            result.message = 'New and old passwords are identical';
            console.error(`[ACCOUNT CHANGE PASSWORD SERVICE]: ${result.message}`);
            return result;
        }
        try {
            // Since user is logged in, a copy of their account information is in the RPI, so there is no need to verify with firebase
            const isSQLValid = await this.isSQLPasswordValid(email, password);
            // If valid password, update firebase and SQL with new password value
            if (isSQLValid) {
                await this.updatePasswordFirebase(email, newPassword);
                result = await this.updatePasswordSQL(email, newPassword); 
                console.log(`[ACCOUNT CHANGE PASSWORD SERVICE]: ${result.message}`);
            } else {
                result.message = 'Email or password is incorrect';
                console.error(`[ACCOUNT CHANGE PASSWORD SERVICE]: ${result.message}`);
            }
        } catch (err) {
            result.message = `There was an error when changing password: ${err}`
            result.status = false
            console.error(`[ACCOUNT CHANGE PASSWORD SERVICE]: ${result.message}`);
        }
        return result;
    }

    // Formats email to allow storage on firebase 
    updateEmailForFirebase(email) {
        return email.replace(/[.@]/g, '_');
    }

    // Searches firebase to see if email exists 
    async findUserInFirebase(email) {
        let result = false;
        try {
            const newEmail = this.updateEmailForFirebase(email);
            // Path to key reference in firebase real time database
            const emailRef = this.fb.ref(`users/${newEmail}`);
            // Check if user exists in firebase
            const val = await emailRef.once('value');
            result = val.exists();
        } catch (err) {
            console.error(`[ACCOUNT SERVICE]: An error has occurred while finding user in firebase: ${err}`);
            result = false;
        }
        return result;
    }

    // Searches to see if email is inside the database
    async findUserInDB(email) {
        const row = await selectQuery(this.db, QUERIES.SELECT_USER_QUERY, email);
        // Check if value is in SQL database
        if (row) {
            return true;
        } else {
            return false;
        }
    }

    // Adds account to SQL database
    async addAccountToDatabase(email, password) {
        let result = { status: false, message: ''};
        const currentDate = formatDate(new Date());
        const insertValues = [email, password, currentDate, currentDate];
        try {
            result = await crudQuery(this.db, QUERIES.INSERT_NEW_ACCOUNT_QUERY, insertValues);
        } catch (err) {
            result.status = false;
            result.message = `An error occured when adding user to SQLite database: ${err}`;
            console.error(`[ACCOUNT SERVICE]: ${result.message}`)
        }
        return result;
    }

    // Adds account to firebase
    async addNewAccountToFirebase(email, password) {
        let result = { status: false, message: ''};
        try {
            const currentDate = formatDate(new Date());
            const encodedEmail = this.updateEmailForFirebase(email);
            // Create reference to database path in firebase
            const ref = this.fb.ref(`users/`);
            // Add values to firebase
            await ref.child(encodedEmail).set({
                password: password,
                createdAt: currentDate,
                lastLogin: currentDate,
                tests: {}
            });
            result.status = true;
            result.message = 'New account successfully added to database';
            console.log(`[ACCOUNT SERVICE]: ${result.message}`)
        } catch (err) {
            result.status = false;
            result.message =  `An error occurred when adding account to firebase: ${err}`;
            console.error(`[ACCOUNT SERVICE]: ${result.message}`);
        }
        return result;
    }

    // Checks if current password matches password in firebase
    async isFirebasePasswordValid(email, password) {
        const encodedEmail = this.updateEmailForFirebase(email)
        const ref = this.fb.ref(`users/` + encodedEmail);
        const val = await ref.once('value');
        const dbVal = val.val();
        // Check if passwords match
        if (dbVal && dbVal.password == password) {
            return true;
        } else {
            return false;
        }
    }
    
    // Checks if current password matches password in SQL database
    async isSQLPasswordValid(email, password) {
        const result = await selectQuery(this.db, QUERIES.CHECK_PASSWORD_QUERY, email);
            // Check if passwords match
            if (result && result.password == password) {
                return true;
            }
        return false;
    }

    // Loads account from firebase into SQL database if user successfully logs into a device without an account present on the device
    async loadFirebaseAccountToSQL(email) {
        const encodedEmail = this.updateEmailForFirebase(email); 
        const ref = this.fb.ref(`users/` + encodedEmail);
        const val = await ref.once('value');
        const firebaseData = val.val();
        const loadData = [email, firebaseData.password, firebaseData.lastLogin, firebaseData.createdAt];
        // Perfrom crud query to insert new account into SQL database
        const result = await crudQuery(this.db, QUERIES.INSERT_NEW_ACCOUNT_QUERY, loadData);
        // Check if query was successful
        if (result.status) {
            console.log('[ACCOUNT SERVICE]: Account successfully loaded from firebase to SQL database');
        } else {
            console.error('[ACCOUNT SERVICE]: Failed to load account from firebase to SQL database');
        }
    }

    // Updates last login value for email in firebase
    async updateLastLoginFirebase(email) {
        const encodedEmail = this.updateEmailForFirebase(email);
        const ref = this.fb.ref(`users/${encodedEmail}`);
        const lastLogin = formatDate(new Date());
        await ref.update({ lastLogin });
    }

    // Updates password value in firebase
    async updatePasswordFirebase(email, password) {
        const encodedEmail = this.updateEmailForFirebase(email);
        const ref = this.fb.ref(`users/${encodedEmail}`);
        await ref.update({ password });
    }

    // Updates last login value for email in SQL database
    async updateLastLoginSQL(email) {
        const lastLogin = formatDate(new Date());
        const updateValues = [lastLogin, email];
        // Perform crud query to update last login time
        const result = await crudQuery(this.db, QUERIES.UPDATE_LOGIN_QUERY, updateValues);
        // Check if query was successful
        if (result.status) {
            console.log('[ACCOUNT SERVICE]: Last login time successfully updated in SQL database');
        } else {
            console.error('[ACCOUNT SERVICE]: Failed to update last login time in SQL database');
        }
    }

    // Updates password value in SQL datbaase
    async updatePasswordSQL(email, password) {
        const updateValues = [password, email];
        // Perform crud query to update password
        const result = await crudQuery(this.db, QUERIES.UPDATE_PASSWORD_QUERY, updateValues);
        return result;
    }
}