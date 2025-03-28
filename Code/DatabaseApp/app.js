import cors from 'cors';
import express from 'express';
import accountRouter from './src/routers/accountRouter.js';
import dataRouter from './src/routers/dataRouter.js';

// Initialze express application
const app = express();

app.use(cors());
app.use(express.json());
app.use('/account', accountRouter);
app.use('/data', dataRouter);

app.listen(10000, () => {
    console.log('[APP ENTRYPOINT]: App is listening on port 10000')
})