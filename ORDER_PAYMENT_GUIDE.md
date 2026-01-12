# Order Management and Payment System Guide

This guide documents the order management APIs and mock payment workflow.

## Table of Contents

1. [Order Management APIs](#order-management-apis)
2. [Payment System](#payment-system)
3. [Error Handling](#error-handling)
4. [Workflow Examples](#workflow-examples)

## Order Management APIs

Base URL: `/api/v1/orders`

### 1. Place Order

**POST** `/api/v1/orders`

Create a new order from cart items.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "shipping_address": "123 Main St, City, State, ZIP",
  "payment_method": "credit_card",
  "order_items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 2,
      "quantity": 1
    }
  ]
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "user_id": 1,
  "total_amount": 1999.98,
  "status": "pending",
  "payment_status": "pending",
  "order_number": "ORD-A1B2C3D4E5F6",
  "shipping_address": "123 Main St, City, State, ZIP",
  "payment_method": "credit_card",
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:00:00Z",
  "order_items": [
    {
      "id": 1,
      "order_id": 1,
      "product_id": 1,
      "quantity": 2,
      "price": 999.99,
      "product_name": "Laptop"
    }
  ]
}
```

**Notes:**
- Validates product availability
- Updates stock quantities
- Clears user's cart after order creation
- Generates unique order number

### 2. Get User Order History

**GET** `/api/v1/orders/my-orders`

Get paginated list of current user's orders.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Query Parameters:**
- `page` (int, default: 1): Page number
- `page_size` (int, default: 20, max: 100): Items per page

**Example:**
```
GET /api/v1/orders/my-orders?page=1&page_size=20
```

**Response:** `200 OK`
```json
{
  "items": [
    {
      "id": 1,
      "user_id": 1,
      "total_amount": 1999.98,
      "status": "processing",
      "payment_status": "paid",
      "order_number": "ORD-A1B2C3D4E5F6",
      "shipping_address": "123 Main St, City, State, ZIP",
      "payment_method": "credit_card",
      "created_at": "2024-01-01T12:00:00Z",
      "updated_at": "2024-01-01T12:00:00Z",
      "order_items": []
    }
  ],
  "total": 10,
  "page": 1,
  "page_size": 20,
  "pages": 1
}
```

### 3. Get All Orders (Admin)

**GET** `/api/v1/orders`

Get paginated list of all orders. **Admin access required.**

**Headers:**
```
Authorization: Bearer <admin_access_token>
```

**Query Parameters:**
- `page` (int, default: 1): Page number
- `page_size` (int, default: 20, max: 100): Items per page

**Response:** `200 OK`
```json
{
  "items": [
    {
      "id": 1,
      "user_id": 1,
      "total_amount": 1999.98,
      "status": "processing",
      "payment_status": "paid",
      "order_number": "ORD-A1B2C3D4E5F6",
      "shipping_address": "123 Main St, City, State, ZIP",
      "payment_method": "credit_card",
      "created_at": "2024-01-01T12:00:00Z",
      "updated_at": "2024-01-01T12:00:00Z",
      "order_items": []
    }
  ],
  "total": 50,
  "page": 1,
  "page_size": 20,
  "pages": 3
}
```

### 4. Get Order by ID

**GET** `/api/v1/orders/{order_id}`

Get a single order by ID.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "user_id": 1,
  "total_amount": 1999.98,
  "status": "processing",
  "payment_status": "paid",
  "order_number": "ORD-A1B2C3D4E5F6",
  "shipping_address": "123 Main St, City, State, ZIP",
  "payment_method": "credit_card",
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:00:00Z",
  "order_items": []
}
```

**Notes:**
- Regular users can only view their own orders
- Admins can view any order

### 5. Update Order Status (Admin)

**PATCH** `/api/v1/orders/{order_id}/status`

Update order status. **Admin access required.**

**Headers:**
```
Authorization: Bearer <admin_access_token>
```

**Request Body:**
```json
{
  "status": "shipped"
}
```

**Valid Statuses:**
- `pending`: Order placed, awaiting processing
- `processing`: Order is being processed
- `shipped`: Order has been shipped
- `delivered`: Order has been delivered
- `cancelled`: Order has been cancelled

**Response:** `200 OK`
```json
{
  "id": 1,
  "user_id": 1,
  "total_amount": 1999.98,
  "status": "shipped",
  "payment_status": "paid",
  "order_number": "ORD-A1B2C3D4E5F6",
  "shipping_address": "123 Main St, City, State, ZIP",
  "payment_method": "credit_card",
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T13:00:00Z",
  "order_items": []
}
```

## Payment System

Base URL: `/api/v1/payments`

### 1. Create Payment

**POST** `/api/v1/payments`

Create a payment record for an order.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "order_id": 1,
  "amount": 1999.98,
  "payment_method": "credit_card"
}
```

**Valid Payment Methods:**
- `credit_card`
- `debit_card`
- `paypal`
- `bank_transfer`
- `cash_on_delivery`

**Response:** `201 Created`
```json
{
  "id": 1,
  "order_id": 1,
  "amount": 1999.98,
  "payment_method": "credit_card",
  "status": "pending",
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "payment_gateway_response": null,
  "failure_reason": null,
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:00:00Z"
}
```

**Notes:**
- Payment amount must match order total
- Only one payment per order allowed
- Generates unique transaction ID

### 2. Process Payment

**POST** `/api/v1/payments/{payment_id}/process`

Process a payment through mock payment gateway.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "order_id": 1,
  "amount": 1999.98,
  "payment_method": "credit_card",
  "status": "completed",
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "payment_gateway_response": "{\"status\": \"success\", \"message\": \"Payment processed successfully\"}",
  "failure_reason": null,
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:01:00Z"
}
```

**Notes:**
- Simulates payment gateway processing
- Automatically marks payment as completed
- Updates order payment status to "paid"
- Updates order status to "processing" if it was "pending"

### 3. Confirm Payment

**POST** `/api/v1/payments/{payment_id}/confirm`

Confirm payment after receiving confirmation from payment gateway.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "success": true,
  "message": "Payment confirmed successfully"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "order_id": 1,
  "amount": 1999.98,
  "payment_method": "credit_card",
  "status": "completed",
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "payment_gateway_response": "Payment confirmed successfully",
  "failure_reason": null,
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:02:00Z"
}
```

**Notes:**
- Can be used for webhook callbacks from payment gateways
- Updates payment status based on success/failure
- Updates order payment status accordingly

### 4. Get Payment by ID

**GET** `/api/v1/payments/{payment_id}`

Get payment information by ID.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "order_id": 1,
  "amount": 1999.98,
  "payment_method": "credit_card",
  "status": "completed",
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "payment_gateway_response": "Payment processed successfully",
  "failure_reason": null,
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T12:01:00Z"
}
```

### 5. Update Payment Status (Admin)

**PATCH** `/api/v1/payments/{payment_id}/status`

Update payment status. **Admin access required.**

**Headers:**
```
Authorization: Bearer <admin_access_token>
```

**Request Body:**
```json
{
  "status": "refunded",
  "failure_reason": null
}
```

**Valid Payment Statuses:**
- `pending`: Payment created, awaiting processing
- `processing`: Payment is being processed
- `completed`: Payment successful
- `failed`: Payment failed
- `refunded`: Payment refunded
- `cancelled`: Payment cancelled

**Response:** `200 OK`
```json
{
  "id": 1,
  "order_id": 1,
  "amount": 1999.98,
  "payment_method": "credit_card",
  "status": "refunded",
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "payment_gateway_response": "Payment processed successfully",
  "failure_reason": null,
  "created_at": "2024-01-01T12:00:00Z",
  "updated_at": "2024-01-01T13:00:00Z"
}
```

## Error Handling

The API includes comprehensive error handling with custom error responses.

### Error Response Format

All errors follow this format:
```json
{
  "error": true,
  "message": "Error message",
  "status_code": 400,
  "path": "/api/v1/orders",
  "errors": []  // Only for validation errors
}
```

### Common Error Codes

- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Missing or invalid authentication token
- **403 Forbidden**: Insufficient permissions
- **404 Not Found**: Resource not found
- **409 Conflict**: Resource conflict (e.g., duplicate)
- **422 Unprocessable Entity**: Validation error
- **500 Internal Server Error**: Server error

### Validation Errors

Validation errors include detailed field information:
```json
{
  "error": true,
  "message": "Validation error",
  "status_code": 422,
  "errors": [
    {
      "field": "body -> order_items",
      "message": "ensure this value has at least 1 item",
      "type": "value_error.list.min_items"
    }
  ],
  "path": "/api/v1/orders"
}
```

## Workflow Examples

### Complete Order and Payment Flow

```bash
# 1. Place Order
curl -X POST http://localhost:8000/api/v1/orders \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_address": "123 Main St, City, State, ZIP",
    "payment_method": "credit_card",
    "order_items": [
      {
        "product_id": 1,
        "quantity": 2
      }
    ]
  }'

# 2. Create Payment
curl -X POST http://localhost:8000/api/v1/payments \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 1,
    "amount": 1999.98,
    "payment_method": "credit_card"
  }'

# 3. Process Payment
curl -X POST http://localhost:8000/api/v1/payments/1/process \
  -H "Authorization: Bearer <access_token>"

# 4. View Order (now shows payment_status: "paid")
curl -X GET http://localhost:8000/api/v1/orders/1 \
  -H "Authorization: Bearer <access_token>"
```

### Admin Workflow

```bash
# 1. View All Orders
curl -X GET "http://localhost:8000/api/v1/orders?page=1&page_size=20" \
  -H "Authorization: Bearer <admin_access_token>"

# 2. Update Order Status
curl -X PATCH http://localhost:8000/api/v1/orders/1/status \
  -H "Authorization: Bearer <admin_access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "shipped"
  }'

# 3. Update Payment Status (if needed)
curl -X PATCH http://localhost:8000/api/v1/payments/1/status \
  -H "Authorization: Bearer <admin_access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "refunded",
    "failure_reason": "Customer requested refund"
  }'
```

## Database Schema

### Payment Table

- `id`: Primary key
- `order_id`: Foreign key to orders (unique)
- `amount`: Payment amount (Decimal)
- `payment_method`: Payment method enum
- `status`: Payment status enum
- `transaction_id`: Unique transaction ID
- `payment_gateway_response`: Gateway response JSON
- `failure_reason`: Failure reason if payment failed
- `created_at`: Creation timestamp
- `updated_at`: Update timestamp

### Order-Payment Relationship

- One order can have one payment (one-to-one)
- Payment status updates automatically update order payment_status
- Order status changes based on payment completion

## Notes

- Payment processing is mocked for demonstration
- In production, integrate with real payment gateways (Stripe, PayPal, etc.)
- Payment confirmation endpoint can be used for webhook callbacks
- All timestamps are in UTC
- Order numbers and transaction IDs are auto-generated
- Stock is automatically updated when orders are created
- Cart is automatically cleared after order creation
