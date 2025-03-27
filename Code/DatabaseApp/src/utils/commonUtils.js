import fs from 'fs';
import sqlite3 from 'sqlite3';
import admin from 'firebase-admin';
import mailer from 'nodemailer';

// Initialize email transporter for email notifications
export function emailTransporter() {
    // Extract email configuration from JSON stored locally
    const emailConfig = JSON.parse(fs.readFileSync('email-config.json', 'utf8'));
    // Create email transporter
    const transporter = mailer.createTransport(emailConfig);
    return { transporter: transporter, serviceEmail: emailConfig.auth.user };
}

// Initialize firebase real time database connection
export function firebaseConnect() {
    // Extract config file from JSON stored locally
    const config = JSON.parse(fs.readFileSync('database-app-config.json', 'utf8'));
    // If application isn't already initialized, create a new application
    if(!admin.apps.length) {
        admin.initializeApp({
            credential: admin.credential.cert(config.config),
            databaseURL: config.databaseURL
        });
    }
    // Create database connection instance
    const db = admin.database()
    return { db: db, app: admin.app() };
}


// Open database and firebase if they are not oppened already
export function openDatabases(database, firebase, app) {
    // If database connection is closed, open connection
    if (!database) {
        database = sqlConnect();
    }
    // If firebase connection is closed, open firebase connection
    if (!firebase) {
        const firebaseConn = firebaseConnect();
        firebase = firebaseConn.db;
        app = firebaseConn.app;
    }
}

// Initialize SQLite database connection
export function sqlConnect() {
    const db = new sqlite3.Database('RPI.db');
    // Sequentially executes create table commands so that if database is empty, tables are created
    db.serialize(() => {
        db.run(`
            CREATE TABLE IF NOT EXISTS AccountInformation (
                email TEXT PRIMARY KEY,
                password TEXT,
                lastLoginDate TEXT,
                accountCreationDate TEXT
            )
        `);
        db.run(`
            CREATE TABLE IF NOT EXISTS TestInformation (
                email TEXT,
                rowNum INTEGER PRIMARY KEY AUTOINCREMENT,
                score REAL,
                timeToComplete TEXT,
                dateOfTest TEXT,
                FOREIGN KEY (email) REFERENCES AccountInformation(email)
            )
        `);
    });
    return db
}

// Returns a formatted string or a date object
export function formatDate(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    const hours = String(date.getHours()).padStart(2, '0');
    const minutes = String(date.getMinutes()).padStart(2, '0');
    const seconds = String(date.getSeconds()).padStart(2, '0');
    return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`;
}