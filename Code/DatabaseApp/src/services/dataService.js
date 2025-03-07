import { formatDate, firebaseConnect, openDatabases, sqlConnect } from '../utils/commonUtils.js';


export class DataService {

    db;
    fb;
    fbApp;

    constructor() {
        this.db = sqlConnect();
        const firebaseConn = firebaseConnect();
        this.fb = firebaseConn.db;
        this.fbApp = firebaseConn.app;
    }

    // Check if email is SQL database
    async findUserInDB(email) {
        const row = await new Promise((resolve, reject) => {
            this.db.get('SELECT email FROM AccountInformation WHERE email = ?', [email], (err, row) => {
                if (err) {
                    reject(err);
                // Row will be null if no value is found from query
                } else {
                    resolve(row);
                }
            });
        });
        return row;
    }

    // Add data into SQL database table
    async addTestResult(email, score, timeToComplete) {
        let result = false;
        try {
            openDatabases(this.db, this.fb, this.fbApp);
            const row = await this.findUserInDB(email);
            // If email exists, add result to SQL table
            if (row) {
                result = new Promise((resolve, rejects) => {
                    // Begin SQL database transaction
                    this.db.run('BEGIN TRANSACTION');
                    // Initialize query and values
                    const currentDate = formatDate(new Date());
                    const insertQuery = `INSERT INTO TestInformation (email, score, timeToComplete, dateOfTest) VALUES (?, ?, ?, ?)`; 
                    const insertValues = [email, score, timeToComplete, currentDate];
                    // Run query
                    this.db.run(insertQuery, insertValues, (err) => {
                        if (err) {
                            console.error(`An error has occurred when inserting values: ${err}`);
                            rejects(false);
                        } else {
                            // When transaction is successful, commit changes to save to local SQL database
                            console.info('Successfully inserted test score data');
                            this.db.run('COMMIT');
                            resolve(true);
                        }
                    });
                });
            } else {
                console.error('Email is not valid');
            }
        } catch (err) {
            result = false;
            console.error(`An error has occured when adding test results: ${err}`);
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
                console.error("Email does not exist");
                return false;
            }
            // Get all test entries for user speciified by email parameter
            const rows = await new Promise((resolve, reject) => {
                // Initialize query and values
                const query = `SELECT score, timeToComplete, dateOfTest FROM TestInformation WHERE email = ?`;
                // Run query
                this.db.all(query, [email], (err, rows) => {
                    if (err) {
                        console.error('Error executing query:', err.message);
                        reject(err);
                        return false;
                    }
                    // If no data, return empty list
                    if (rows.length === 0) {
                        console.log(`No data found for email: ${email}`);
                        resolve([]);
                        return false;
                    }
                    // Return map of all row data associated with email
                    console.log(`Found ${rows.length} rows for email: ${email}`);
                    resolve(rows);
                });
            });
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
                console.log(`Added ${Object.keys(updates).length} new entries to Firebase`);
            } else {
                console.log('No new entries to add to Firebase');
            }
        } catch (error) {
            console.error('Error during data transfer:', error);
            return false;
        }
        return true;
    }

    // Update email value to allow to act as a key in the firebase real time database
    updateEmailForFirebase(email) {
        return email.replace(/[.@]/g, '_');
    }

    // Get test results from local database
    async getTestResults(email) {
        let result = [];
        try {
            const emailExists = await this.findUserInDB(email);
            if (!emailExists) {
                console.log('Email does not exist');
                return false;
            }
            const responseQuery = `SELECT score, timeToComplete, dateOfTest FROM TestInformation WHERE email = ? ORDER BY dateOfTest DESC LIMIT 10`;
            const responseValue = [email];
            result = await new Promise((resolve, reject) => {
                this.db.all(responseQuery, responseValue, (err, rows) => {
                    if (err) {
                        console.error(`There was an error retrieving tests for ${email}: ${err}`);
                        reject(err);
                    } else {
                        resolve(rows);
                    }
                });
            });
        } catch (err) {
            console.error(`An error has occured when getting test results: ${err}`);
            result = [];
        }
        return result;
    }
}