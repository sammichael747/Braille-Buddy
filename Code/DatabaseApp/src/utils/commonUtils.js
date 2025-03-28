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

// Send email notification
export async function sendEmailNotification(transporter, serviceEmail, email, subject, message) {
    const mail = {
        from: `"The BrailleBuddy Team" <${serviceEmail}>`,
        to: email,
        subject: subject,
        text: message
    };
    // Send email using the transporter
    transporter.sendMail(mail, (err, info) => {
        if (err) {
            result.error = `[EMAIL UTILS]: An error occurred when sending email: ${err}`;
            result.status = false;
            console.error(result.error);
        } else {
            console.log(`[EMAIL UTILS]: Email sent: ${info.response}`);
    }});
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