export const QUERIES = {
    SELECT_USER_QUERY: 'SELECT email FROM AccountInformation WHERE email = ?',
    INSERT_NEW_ACCOUNT_QUERY: 'INSERT INTO AccountInformation (email, password, lastLoginDate, accountCreationDate) VALUES (?, ?, ?, ?)',
    UPDATE_PASSWORD_QUERY: 'UPDATE AccountInformation SET password = ? WHERE email = ?',
    UPDATE_LOGIN_QUERY: 'UPDATE AccountInformation SET lastLoginDate = ? WHERE email = ?',
    CHECK_PASSWORD_QUERY: 'SELECT password FROM AccountInformation WHERE email = ?',
    INSERT_TEST_RESULT_QUERY: 'INSERT INTO TestInformation (email, score, timeToComplete, dateOfTest) VALUES (?, ?, ?, ?)',
    FIND_TEST_VALUES_QUERY: 'SELECT score, timeToComplete, dateOfTest FROM TestInformation WHERE email = ?',
    SELECT_TOP_TEN_SCORES_QUERY: 'SELECT score, timeToComplete, dateOfTest FROM TestInformation WHERE email = ? ORDER BY dateOfTest DESC LIMIT 10'
}

// This function runs all SELECT queries. Since all SELECT queries take email as the only parameter, we are able to use only the email parameter
export async function selectQuery(database, query, email) {
    const result = await new Promise((resolve, reject) => {;
        database.get(query, [email], (err, row) => {
            if (err) {
                console.log(`[SELECT QUERY FUNCTION]: An error has occurred when performing query: ${err}`);
                reject(err);
            } else {
                console.log(`[SELECT QUERY FUNCTION]: Successfully performed query: ${query}`);
                resolve(row);
            }
        });
    });
    return result;
}

// This function runs all CRUD-based queries given a list of parameters.
export async function crudQuery(database, query, parameters) {
    let message = '[CRUD QUERY FUNCTION]: ';
    const status = await new Promise((resolve) => {
        // Initialize transaction for SQLITE database
        database.run('BEGIN TRANSACTION');
        // Run query
        database.run(query, parameters, (err) => {
            if (err) {
                message = `[CRUD QUERY FUNCTION]: An error has occurred when performing query: ${err}`;
                console.error(message);
                resolve(false);
            } else {
                // Commit changes into SQLITE database
                database.run('COMMIT');
                message = `[CRUD QUERY FUNCTION]: Successfully performed and committed query: ${query}`;
                resolve(true);
            }
        });
    });
    return { status, message };
}

export async function getValueFromQuery(database, query, parameters) {
    const result = await new Promise((resolve, reject) => {
        database.all(query, parameters, (err, row) => {
            if (err) {
                console.log(`[GET VALUE QUERY FUNCTION]: An error has occurred when performing query: ${err}`);
                reject(err);
            } else {
                console.log(`[GET VALUE QUERY FUNCTION]: Successfully performed query: ${query}`);
                resolve(row);
            }
        });
    });
    return result;
}