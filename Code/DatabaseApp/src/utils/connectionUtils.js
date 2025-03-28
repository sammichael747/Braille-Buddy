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