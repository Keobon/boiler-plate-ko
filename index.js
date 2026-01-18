const express = require('express');
const app = express();
const port = 5000;
const bodyParser = require('body-parser');
const { User } = require('./models/user');

//application/x-www-form-urlencoded
app.use(bodyParser.urlencoded({ extended: true }));

//application/json
app.use(bodyParser.json());

const mongoose = require('mongoose');
mongoose
  .connect(
    'mongodb+srv://ryqhd0416:ansryqhd0428%40@wind-monitoring.13lrlhw.mongodb.net/sensor_readings?appName=wind-monitoring'
  )
  .then(() => console.log('MongoDB Connected...'))
  .catch((err) => console.log(err));

app.get('/', (req, res) => {
  res.send('Hello World!---멀보니-ㅋㅋㅋ');
});

app.post('/register', async (req, res) => {
  //회원가입 할 때 필요한 정보들을 client에서 가져오면
  // 그것들을 데이터 베이스에 넣어준다.

  try {
    const user = new User(req.body);
    await user.save();

    return res.status(200).json({
      success: true,
    });
  } catch (err) {
    return res.status(500).json({
      success: false,
      err,
    });
  }
});

app.listen(port, () => {
  console.log(`Example app listening on port ${port}`);
});
