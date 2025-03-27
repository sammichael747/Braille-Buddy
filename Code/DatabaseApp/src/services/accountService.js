import { formatDate, firebaseConnect, sqlConnect, openDatabases, emailTransporter } from '../utils/commonUtils.js';


export class AccountService {

    db;             // SQLite Database
    fb;             // Firebase Real Time Database
    fbApp;          // Firebase App
    regex;          // Basic password and email regex
    transporter;    // Email transporter
    serviceEmail;   // Email used to send notifications

    constructor() {
        this.db = sqlConnect();
        const firebaseConn = firebaseConnect();
        const emailConn = emailTransporter();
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
            console.error(result.message);
            return result;
        }
        else if (!this.regex.password.test(password)) {
            result.message = 'Invalid password';
            console.error(result.message);
            return result;
        }
        try {
            // Find row with email in SQL table and if email key exists in real time database
            const sqliteRow = await this.findUserInDB(email);
            const firebaseEmailExists =  await this.findUserInFirebase(email);
            // If both do not exist, create new user
            if (!sqliteRow && !firebaseEmailExists) {
                const firebaseResult = await this.addNewAccountToFirebase(email, password);
                // If storing in firebase failed, return before values are stored in SQL database
                if (!firebaseResult.status) {
                    return firebaseResult;
                } else {
                    // Store in SQL database
                    result = await this.addNewAccountToDatabase(email, password);
                    const subject = 'BrailleBuddy Account Created';
                    const message = 'Your account has been created successfully. Thank you for registering with BrailleBuddy. We hope you enjoy using our device!';
                    // Send email notification to user
                    await this.sendEmailNotification(email, subject, message);
                }
            } else {
                result.message = 'Email is in use';
                console.error(result.message);
            }
        } catch (err) {
            message = `There was an error when creating the user: ${err}`;
            result = { status: false, message: message };
            console.error(message);
        }
        return result;
    }

    // Function that send email notification to user
    async sendEmailNotification(email, subject, message) {
        const mail = {
            from: `"The BrailleBuddy Team" <${this.serviceEmail}>`,
            to: email,
            subject: subject,
            text: message
        };
        // Send email using the transporter
        this.transporter.sendMail(mail, (err, info) => {
            if (err) {
                result.error = `An error occurred when sending email: ${err}`;
                result.status = false;
                console.error(result.error);
            } else {
                console.log(`Email sent: ${info.response}`);
        }});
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
                console.log('User has successfully logged in');
                await this.updateLastLoginFirebase(email);
                await this.updateLastLoginSQL(email);
                return { status: true, message: 'User has successfully logged in' };
            }
            // Check if email and password pair match up in firebase
            const isFirebaseValid = await this.isFirebasePasswordValid(email, password);
            // If valid, load account onto local SQL database and update last login times
            if (isFirebaseValid) {
                await this.loadFirebaseAccountToSQL(email);
                await this.updateLastLoginFirebase(email);
                await this.updateLastLoginSQL(email);
                console.log('User has successfully logged in. Data has been loaded from Firebase');
                return { status: true, message: 'User has successfully logged in' };
            } else {
                result.message = 'Email or password is invalid';
            }
        } catch (err) {
            result.message = `There was an error when logging in: ${err}`;
            result.status = false;
            console.error(result.message);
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
            console.error(result.message);
            return result;
        }
        // Check if new password and old password are the same
        if (newPassword == password) {
            result.message = 'New and old passwords are identical';
            console.error(result.message);
            return result;
        }
        try {
            // Since user is logged in, a copy of their account information is in the RPI, so there is no need to verify with firebase
            const isSQLValid = await this.isSQLPasswordValid(email, password);
            // If valid password, update firebase and SQL with new password value
            if (isSQLValid) {
                result.status = true;
                result.message = 'User has successfully changed password';
                await this.updatePasswordFirebase(email, newPassword);
                await this.updatePasswordSQL(email, newPassword); 
                console.log(result.message);
            } else {
                result.message = 'Email or password is incorrect';
                console.error(result.message);
            }
        } catch (err) {
            result.message = `There was an error when changing password: ${err}`
            result.status = false
            console.error(result.message);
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
            console.error(`An error has occurred while finding user in firebase: ${err}`);
            result = false;
        }
        return result;
    }

    // Searches to see if email is inside the database
    async findUserInDB(email) {
        let result = false;
        const sqliteRow = await new Promise((resolve, reject) => {
            // Search AccountInformation table in database for email
            const searchQuery = 'SELECT email FROM AccountInformation WHERE email = ?';
            this.db.get(searchQuery, [email], (err, sqliteRow) => {
                if (err) {
                    reject(err);
                } else {
                    resolve(sqliteRow);
                }
            });
        });
        // Check if value is in SQL database
        if (sqliteRow) {
            result = true;
        } else {
            result = false;
        }
        return result;
    }

    // Adds account to SQL database
    async addNewAccountToDatabase(email, password) {
        let result = { status: false, message: ''};
        try {
            result.status = await new Promise((resolve, reject) => {
                // Begin SQLite transaction to save results into database
                this.db.run('BEGIN TRANSACTION');
                // Initialize query, values to insert, and current date in specific format
                const currentDate = formatDate(new Date());
                const insertQuery = `INSERT INTO AccountInformation (email, password, lastLoginDate, accountCreationDate) VALUES (?, ?, ?, ?)`;
                const insertValues = [email, password, currentDate, currentDate];
                // Run query to insert values into SQL database
                this.db.run(insertQuery, insertValues, (err) => {
                    if (err) {
                        result.message = `Error occured when inserting into database: ${err}`;
                        console.error(result.message);
                        reject(false);
                    } else {
                        // If values are inserted, execute a commit so that values are saved into datbaase
                        result.message = 'Successfully inserted data into databases';
                        console.log(result.message);
                        this.db.run("COMMIT");
                        resolve(true);
                    }
                });
            });
        } catch (err) {
            result.status = false;
            result.message = `An error occured when adding user to SQLite database: ${err}`;
            console.error(result.message)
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
            console.log(result.message)
        } catch (err) {
            result.status = false;
            result.message =  `An error occurred when adding account to firebase: ${err}`;
            console.error(result.message);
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
        const result = await new Promise((resolve, reject) => {
            const searchQuery = 'SELECT password FROM AccountInformation WHERE email = ?';
            this.db.get(searchQuery, [email], (err, row) => {
              if (err) {
                reject(err);
              } else {
                resolve(row);
              }
            });
          });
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
        await new Promise((resolve, reject) => {
            // Begin SQL transaction to save values into database
            this.db.run("BEGIN TRANSACTION");
            // Initialize query and values
            const loadQuery = 'INSERT INTO AccountInformation (email, password, lastLoginDate, accountCreationDate ) VALUES (?, ?, ?, ?)';
            // Run query
            this.db.run(loadQuery, [email, firebaseData.password, firebaseData.lastLogin, firebaseData.createdAt], (err, row) => {
                if (err) {
                    reject(err);
                } else {
                    // If successful, commit values to save into SQL database
                    this.db.run("COMMIT");
                    resolve(row)
                }
            });
        });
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
        await new Promise((resolve, reject) => {
            // Begin SQL transaction to save values into database
            this.db.run("BEGIN TRANSACTION");
            // Initialize query and values
            const lastLogin = formatDate(new Date());
            const updateQuery = 'UPDATE AccountInformation SET lastLoginDate = ? WHERE email = ?';
            // Run query
            this.db.run(updateQuery, [lastLogin, email], (err) => {
                if (err) {
                    reject(err);
                } else {
                    // If successful, commit values to save into SQL database
                    this.db.run("COMMIT");
                    resolve();
                }
            });
        });
    }

    // Updates password value in SQL datbaase
    async updatePasswordSQL(email, password) {
        await new Promise((resolve, reject) => {
            // Begin SQL transaction to save values into database
            this.db.run("BEGIN TRANSACTION");
            // Initialize query and values
            const updateQuery = 'UPDATE AccountInformation SET password = ? WHERE email = ?';
            // Run query
            this.db.run(updateQuery, [password, email], (err) => {
                if (err) {
                    reject(err);
                } else {
                    // If successful, commit values to save into SQL database
                    this.db.run("COMMIT");
                    resolve();
                }
            });
        });
    }
}