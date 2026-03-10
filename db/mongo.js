const mongoose = require('mongoose');

mongoose.connect(process.env.MONGO_URI)
  .then(() => console.log('MongoDB connected'))
  .catch(err => console.error('MongoDB connection error:', err));

const itemSchema = new mongoose.Schema({
  name: String,
  value: Number,
  createdAt: Date
});

const Item = mongoose.model('Item', itemSchema);

module.exports = {
  create: async (data) => {
    const item = new Item({ ...data, createdAt: new Date() });
    await item.save();
    return item;
  },
  getAll: async () => await Item.find()
};