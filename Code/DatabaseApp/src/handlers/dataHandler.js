import { DataService } from "../services/dataService.js";

export class DataHandler {

    dataService;

    constructor() {
        this.dataService = new DataService();
    }

    // Route handler to add test data into SQL database
    async addTestToDB(request, response) {
        const { email, score, duration } = request.body;
        if (!email || score == null || score == undefined || duration == null || duration == undefined) {
            return response.status(400).json({code: 400, error: 'Not all fields are present in request'});
        }
        try {
            // Run program to add test results to local SQL database
            const result = await this.dataService.addTestResult(email, score, duration);
            // Check if successful and return corresponding code and message
            if (result.status) {
                return response.status(200).json({code: 200, message: 'Added values to database'});
            } else {
                return response.status(400).json({code: 400, message: 'Failed to add values to database'});
            }
        } catch (err) {
            return response.status(500).json({code: 500, message: `Internal server error: ${err}`});
        }
    }

    // Route handler to get test entries from SQL database
    async getDataFromDB(request, response) {
        const email  = request.query.email;
        if (!email) {
            return response.status(400).json({code: 400, error: 'Email is not present in query of request'}); 
        }
        try {
            // Run program to get test results stored in local database
            const result = await this.dataService.getTestResults(email);
            // Check if successful and return corresponding code and message
            if (result.length > 0) {
                return response.status(200).json({code: 200, message: 'Retrieved values from database', data: result});
            } else {
                return response.status(400).json({code: 400, message: 'Failed to retrieve values from database'});
            }
        } catch (err) {
            return response.status(500).json({code: 500, message: `Internal server error: ${err}`});
        }
    }

    // Route handler to upload data from local SQL database to firebase real time database
    async uploadToFirebase(request, response) {
        const email = request.query.email;
        if (!email) {
            return response.status(400).json({code: 400, error: 'Email is not present in request'}); 
        }
        try {
            // Run program to upload test results into firebase real time database from SQL database
            const result = await this.dataService.pushToFirebase(email);
            // Check if successful and return corresponding code and message
            if (result) {
                return response.status(200).json({code: 200, message: 'Pushed values to cloud'});
            } else {
                return response.status(400).json({code: 400, message: 'Failed to upload data to cloud'});
            }
        } catch (err) {
            return response.status(500).json({code: 500, message: `Internal server error: ${err}`});
        }
    }
}