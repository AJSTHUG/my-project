// src/utils/api.js
const BASE_URL = "http://127.0.0.1:8000"; // Django 后端地址

export function fetchChartData(homeworkId) {
  return fetch(`${BASE_URL}/homework/chart/${homeworkId}/`)
    .then(res => res.json());
}