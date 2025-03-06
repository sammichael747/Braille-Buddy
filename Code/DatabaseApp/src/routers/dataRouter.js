import express from 'express';
import { DataHandler } from '../handlers/dataHandler.js';

// Initialize router and handler
const router = express.Router();
const handler = new DataHandler();


// Route to add test data to database
router.post('/addEntry', async (request, response) => await handler.addTestToDB(request, response));

// Route to upload test data onto cloud
router.post('/upload', async (request, response) => await handler.uploadToFirebase(request, response));

// Route to return all tests from local device
router.get('/tests', async (request, response) => await handler.getDataFromDB(request,response));

export default router;