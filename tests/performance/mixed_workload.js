
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
    stages: [
        { duration: '10s', target: 5 },
        { duration: '20s', target: 5 },
        { duration: '5s', target: 0 },
    ],

    thresholds: {
        http_req_duration: ['p(95)<500'],
        'http_req_duration{endpoint:products}': ['p(95)<500'],
        'http_req_duration{endpoint:orders}': ['p(95)<500'],
        http_req_failed: ['rate<0.01'],
        checks: ['rate==1.0'],
    },
};

const BASE_URL = 'http://127.0.0.1:8000';

export default function () {

    // GET: Retrieve products
    const productsResponse = http.get(
        `${BASE_URL}/products`,
        { tags: { endpoint: 'products' } }
    );

    check(productsResponse, {
        'GET products: status is 200': (r) => r.status === 200,
        'GET products: returns 5 products': (r) =>
            r.json().total_products === 5,
    });

    // POST: Create a new order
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
            tags: { endpoint: 'orders' },
        }
    );

    check(orderResponse, {
        'POST order: status is 201': (r) => r.status === 201,
        'POST order: returns confirmed order': (r) =>
    r.json().status === 'confirmed',
    });

    sleep(1);
}
