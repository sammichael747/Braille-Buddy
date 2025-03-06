import express from "express";
import { AccountHandler } from "../handlers/accountHandler.js"; 

// Initialize router and handler
const router = express.Router();
const handler = new AccountHandler();

// Route to create a new account
router.post('/signUp', async (request, response) => await handler.signUp(request, response));

// Route to login into account
router.post('/login', async (request, response) => await handler.loginUser(request, response));

// Route to change account password
router.post('/changePassword', async (request, response) => await handler.changePassword(request, response));

export default router;