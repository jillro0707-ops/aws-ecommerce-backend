# GameStart – AWS Serverless E-Commerce Backend
A serverless e-commerce backend built on AWS for a mock gaming store. Customers can browse products and simulate purchases through an HTTP API.

## Architecture
![Architecture Diagram](diagram.png)

## Services Used
AWS Lambda – handles business logic for product browsing and purchase simulation

API Gateway – exposes two HTTP API endpoints to the client

DynamoDB – stores product data, promotion flags, and order history

S3 – stores product images, with object URLs referenced in DynamoDB

SQS (FIFO) – mocks a payment processing queue

DynamoDB Streams – triggers a logging Lambda on every new order


## How It Works
Two HTTP API endpoints handle all customer interactions:


GET /items – returns product listings and any active promotions

PUT /items/{id} – simulates a purchase, reduces stock by 1, and creates an order record


Every new order triggers a DynamoDB Stream, which calls a logging Lambda that queues a message to a FIFO SQS queue to simulate a payment.
