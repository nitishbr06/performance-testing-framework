
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
    stages: [
        { duration: '15s', target: 1000 },
        { duration: '30s', target: 1000 },
        { duration: '15s', target: 0 },
    ],

    thresholds: {
        http_req_duration: ['p(95)<500'],
        http_req_failed: ['rate<0.01'],
        checks: ['rate==1.0'],
    },
};

const BASE_URL = 'http://127.0.0.1:8000';

export default function () {
    const response = http.get(`${BASE_URL}/products`);

    check(response, {
        'status is 200': (r) => r.status === 200,
        'response has products': (r) =>
            JSON.parse(r.body).total_products === 5,
    });

    sleep(1);
}