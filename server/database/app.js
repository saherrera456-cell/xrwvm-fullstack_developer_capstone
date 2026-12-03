const express = require('express');
const fs = require('fs');
const cors = require('cors');
const app = express();
const port = 3030;

app.use(cors());
app.use(require('body-parser').urlencoded({ extended: false }));
app.use(express.json());

// Leer los datos desde la carpeta data
const reviews_data = JSON.parse(fs.readFileSync("./data/reviews.json", 'utf8'));
const dealerships_data = JSON.parse(fs.readFileSync("./data/dealerships.json", 'utf8'));

const reviews = reviews_data.reviews || reviews_data;
const dealerships = dealerships_data.dealerships || dealerships_data;

app.get('/', (req, res) => {
  res.send("Welcome to the Dealership API");
});

// Todas las reseñas
app.get('/fetchReviews', (req, res) => {
  res.json(reviews);
});

// Reseñas por dealer
app.get('/fetchReviews/dealer/:id', (req, res) => {
  const filtered = reviews.filter(r => r.dealership == req.params.id);
  res.json(filtered);
});

// Todos los dealers
app.get('/fetchDealers', (req, res) => {
  res.json(dealerships);
});

// Dealers por estado
app.get('/fetchDealers/:state', (req, res) => {
  const filtered = dealerships.filter(d => d.state === req.params.state);
  res.json(filtered);
});

// Dealer por ID
app.get('/fetchDealer/:id', (req, res) => {
  const filtered = dealerships.filter(d => d.id == req.params.id);
  res.json(filtered);
});

// Insertar reseña (simulado)
app.post('/insert_review', (req, res) => {
  const data = req.body;
  const newReview = {
    id: reviews.length + 1,
    ...data
  };
  reviews.push(newReview);
  res.json(newReview);
});

// Cars
const cars_data = JSON.parse(fs.readFileSync("./data/car_records.json", 'utf8'));

app.get('/fetchCars', (req, res) => {
  res.json(cars_data);
});

app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});
