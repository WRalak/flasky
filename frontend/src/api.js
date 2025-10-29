

import axios from 'axios';

const api = axios.create({
  withCredentials: true // sends httpOnly cookie
});

export default api;