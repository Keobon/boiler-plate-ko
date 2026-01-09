const express = require('express');
const app = express();
const port = 5000;

const mongoose = require('mongoose');
mongoose
  .connect(
    'mongodb+srv://ryqhd0416:ansryqhd0428%40@wind-monitoring.13lrlhw.mongodb.net/sensor_readings?appName=wind-monitoring'
  )
  .then(() => console.log('MongoDB Connected...'))
  .catch((err) => console.log(err));

app.get('/', (req, res) => {
  res.send('Hello World!---dffd-');
});

app.listen(port, () => {
  console.log(`Example app listening on port ${port}`);
});
