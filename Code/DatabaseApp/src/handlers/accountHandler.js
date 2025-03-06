import { AccountService } from "../services/accountService.js";


export class AccountHandler {
    
    accountService;

    constructor() {
        this.accountService = new AccountService();
    }

    // Route handler to sign up and create account for Braille Buddy
    async signUp(request, response) {
        const { email, password } = request.body;
        // Check if values are present from request body
        if (!email || !password) {
            return response.status(400).json({code: 400, error: 'User has not submitted the required fields'});
        }
        try {
            // Run program to create an account
            const result = await this.accountService.createUser(email, password);
            // Check if successful and return corresponding code and message
            if (result.status) {
                return response.status(200).json({code: 200, message: result.message});
            } else {
                return response.status(400).json({code: 400, message: result.message});
            }
        } catch (err) {
            return response.status(500).json({code: 500, message: `Internal server error: ${err}`});
        }
    }

    // Route handler to authenticate user login
    async loginUser(request, response) {
        const { email, password } = request.body;
        // Check if values are present from request body
        if (!email || !password) {
            return response.status(400).json({code: 400, error: 'User has not submitted the required fields'});
        }
        try {
            // Run program to authenticate user login
            const result = await this.accountService.login(email, password);
            // Check if successful and return corresponding code and message
            if (result.status) {
                return response.status(200).json({code: 200, message: result.message});
            } else {
                return response.status(400).json({code: 400, message: result.message});
            }
        } catch (err) {
            return response.status(500).json({code: 500, message: `Internal server error: ${err}`});
        }
    }

    // Route handler to change user passwords
    async changePassword(request, response) {
        const { email, password, newPassword } = request.body;
        // Check if values are present from request body
        if (!email || !password || !newPassword) {
            return response.status(400).json({code: 400, error: 'User has not submitted the required fields'});
        }
        try {
            // Run program to change password
            const result = await this.accountService.changePassword(email, password, newPassword);
            // Check if successful and return corresponding code and message
            if (result.status) {
                return response.status(200).json({code: 200, message: result.message});
            } else {
                return response.status(400).json({code: 400, message: result.message});
            }
        } catch (err) {
            return response.status(500).json({code: 500, message: `Internal server error: ${err}`});
        }
    }
}