import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
    stages: [
        { duration: '15s', target: 25 },
        { duration: '15s', target: 50 },
        { duration: '15s', target: 100 },
        { duration: '15s', target: 250 },
        { duration: '15s', target: 500 },
        { duration: '10s', target: 0 },
    ],

    thresholds: {
        http_req_duration: ['p(95)<500'],
        http_req_failed: ['rate<0.01'],
        checks: ['rate==1.0'],
    },
};

const BASE_URL = 'http://127.0.0.1:8000';

export default function () {
    const productsResponse = http.get(`${BASE_URL}/products`);

    check(productsResponse, {
        'GET products: status is 200': (r) => r.status === 200,
    });

    const orderPayload = JSON.stringify({
        product_id: 1,
        quantity: 1,
        customer_id: __VU,
    });

    const orderResponse = http.post(
        `${BASE_URL}/orders`,
        orderPayload,
        {
            headers: { 'Content-Type': 'application/json' },
        }
    );

    check(orderResponse, {
        'POST order: status is 201': (r) => r.status === 201,
    });

    sleep(1);
}