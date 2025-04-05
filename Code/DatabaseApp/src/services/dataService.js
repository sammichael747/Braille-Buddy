import { formatDate, openDatabases, sendEmailNotification } from '../utils/commonUtils.js';
import { emailTransporter, firebaseConnect, sqlConnect } from '../utils/connectionUtils.js';
import { QUERIES, crudQuery, selectQuery, getValueFromQuery } from '../utils/queryUtils.js';

export class DataService {

    db;             // SQLite Database
    fb;             // Firebase Real Time Database
    fbApp;          // Firebase App
    serviceEmail;   // Email used to send notifications
    transporter;    // Email transporter

    constructor() {
        this.db = sqlConnect();
        const emailConn = emailTransporter();
        const firebaseConn = firebaseConnect();
        this.fb = firebaseConn.db;
        this.fbApp = firebaseConn.app;
        this.serviceEmail = emailConn.serviceEmail;
        this.transporter = emailConn.transporter;
    }

    // Add data into SQL database table
    async addTestResult(email, score, timeToComplete) {
        let result = false;
        try {
            openDatabases(this.db, this.fb, this.fbApp);
            const status = await this.findUserInDB(email);
            const currentDate = formatDate(new Date());
            // If email exists, add result to SQL table
            if (status) {
                const insertValues = [email, score, timeToComplete, currentDate]
                result = await crudQuery(this.db, QUERIES.INSERT_TEST_RESULT_QUERY, insertValues);
                if (result.status) {
                    console.log(`[DATA ADD TEST SERVICE]: Successfully added test result for ${email}`);
                    const subject = `BrailleBuddy Test Completed on ${currentDate}`;
                    const message = 'Your account has successfully completed a test on the BrailleBuddy plaform.\n\n' + `You received a score of ${score}.\n\nYou completed the test in ${timeToComplete}.\n\n` + 'Thank you for using BrailleBuddy!';
                    // Send email notification to user
                    await sendEmailNotification(this.transporter, this.serviceEmail, email, subject, message);
                } else {
                    console.error(`[DATA ADD TEST SERVICE]: Failed to add test result for ${email}`);
                }
            } else {
                console.error('[DATA ADD TEST SERVICE]: Email is not valid');
            }
        } catch (err) {
            result = false;
            console.error(`[DATA ADD TEST SERVICE]: An error has occured when adding test results: ${err}`);
        }
        return result;
    }

    // Push test results from SQL database to firebase
    async pushToFirebase(email) {
        try {
            openDatabases(this.db, this.fb, this.fbApp);
            // Check if email exists
            const emailExists = await this.findUserInDB(email);
            if (!emailExists) {
                console.error('[DATA PUSH TO CLOUD SERVICE]: Email does not exist');
                return false;
            }
            const rows = await getValueFromQuery(this.db, QUERIES.FIND_TEST_VALUES_QUERY, [email])
            // Get all test entries for user speciified by email parameter
            const encodedEmail = this.updateEmailForFirebase(email);
            // Create reference to firebase real time database's test entries for the specified email
            const ref = this.fb.ref(`users/${encodedEmail}/tests`);
            let index = 0;
            // Retrieve all values under the path declared by the reference
            const snapshot = await ref.once('value');
            const existingData = [];
            if (snapshot.exists()) {
                const data = snapshot.val();
                // Check if data is empty
                if (data) {
                    // Get number array of indicies from existing data within firebase
                    const indices = Object.keys(data)
                        .map(key => parseInt(key))
                        .filter(key => !isNaN(key));
                    // Calculate next index
                    if (indices.length > 0) {
                        index = Math.max(...indices) + 1;
                        // Collect all existing data entries for comparison
                        Object.values(data).forEach(entry => {
                            existingData.push(JSON.stringify({
                                score: entry.score,
                                timeToComplete: entry.timeToComplete,
                                dateOfTest: entry.dateOfTest
                            }));
                        });
                    }
                }
            }
            const updates = {};
            for (const row of rows) {
                // Convert current row to string for comparison
                const rowString = JSON.stringify({
                    score: row.score,
                    timeToComplete: row.timeToComplete,
                    dateOfTest: row.dateOfTest
                });
                // Only add if this exact combination doesn't exist yet
                if (!existingData.includes(rowString)) {
                    updates[index.toString()] = row;
                    index++;
                }
            }
            // Add updates map to entries pointed by the reference
            if (Object.keys(updates).length > 0) {
                await ref.update(updates);
                console.log(`[DATA PUSH TO CLOUD SERVICE]: Added ${Object.keys(updates).length} new entries to Firebase`);
            } else {
                console.log('[DATA PUSH TO CLOUD SERVICE]: No new entries to add to Firebase');
            }
        } catch (err) {
            console.error(`[DATA PUSH TO CLOUD SERVICE]: Error during data transfer: ${err}`);
            return false;
        }
        return true;
    }

    // Get test results from local database
    async getTestResults(email) {
        let result = [];
        try {
            const status = await this.findUserInDB(email);
            if (!status) {
                console.error('[DATA GET RESULTS SERVICE]: Email does not exist');
                return [];
            }
            result = await getValueFromQuery(this.db, QUERIES.SELECT_TOP_TEN_SCORES_QUERY, [email]);
            console.log('[DATA GET RESULTS SERVICE]: Results have been successfully retrieved')
        } catch (err) {
            console.error(`[DATA GET RESULTS SERVICE]: An error has occured when getting test results: ${err}`);
            result = [];
        }
        return result;
    }

    // Update email value to allow to act as a key in the firebase real time database
    updateEmailForFirebase(email) {
        return email.replace(/[.@]/g, '_');
    }

    // Check if email is SQL database
    async findUserInDB(email) {
        const row = await selectQuery(this.db, QUERIES.SELECT_USER_QUERY, email);
        // Check if row exists in SQL database
        if (row) {
            return true;
        }
        return false;
    }
}
