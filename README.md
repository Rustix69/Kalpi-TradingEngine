# Kalpi Portfolio Trade Execution Engine

## Context
At Kalpi Capital, our core engine relies on executing systematic, quantitative, factor-based portfolios flawlessly. As a Kalpi Builder, you will be responsible for the infrastructure that connects our quantitative models to the real world.

## Problem Statement
Design and implement an end-to-end Portfolio Trade Execution Engine.

The engine must take a desired portfolio state (a list of stocks and their target quantities), authenticate with a user's stock broker, and automatically execute the necessary trades in a single click.

## Core Workflows & Requirements

### 1. Broker Integration & Authentication
- The system must support at least 5 major Indian brokers (e.g., Zerodha, Fyers, AngelOne, Groww, Upstox/Indiabulls).
- Implement a standardized Adapter Pattern or interface so that adding a 6th broker requires minimal code changes.
- Note on Open Source: If an existing, reliable open-source module is used to normalize broker connections instead of building from scratch, proper justification must be provided along with a clear explanation of its underlying mechanics.

### 2. Execution Logic (The Core Engine)
The engine must determine the "delta" between the user's current holdings and the new target portfolio.

- **First-Time Portfolio**:  
  If the user has no existing holdings, execute `BUY` orders for the listed stocks and quantities.

- **Portfolio Rebalancing**:  
  In the case of rebalancing an existing portfolio, the engine does not need to calculate the delta.  
  The input payload will directly provide explicit instructions, such as:
  - `SELL`: Specific quantities of existing stocks to exit.
  - `BUY (New)`: Specific quantities of new stocks to purchase.
  - `REBALANCE (Adjust)`: Specific quantity changes (buy/sell) for existing overlapping stocks.

### 3. Notification System
Once the execution (first-time or rebalance) is complete, trigger a notification back to the consumer.  
This can be implemented as a mocked Webhook, WebSocket event, or a simple email/console log for the purpose of the assignment, summarizing the executed trades and any failed orders.

## Technical Specifications
- **Backend Framework**: Python (FastAPI)
- **Deployment**: Fully containerized using Docker (includes `Dockerfile` and `docker-compose.yml`)
- **Architecture**: Follows best practices for trading systems, including modularity, clear separation of concerns, and robust error handling for API rate limits and failed trades.
- **Bonus (Brownie Points)**: A basic frontend interface (in any framework or language) to visually test the flow  
  (upload target portfolio → connect broker → click execute → view results).

## Architecture Diagram

![Kalpi Trade Execution Engine Architecture](/home/traderx/.cursor/projects/home-traderx-KalpiTradingEngine/assets/trade-execution-architecture.png)

## High-Level Flow
1. Client sends an execution request to `POST /api/v1/execute`.
2. FastAPI route forwards payload to `ExecutionEngine`.
3. Engine resolves the selected broker adapter and authenticates once.
4. Engine iterates orders (`BUY`, `SELL`, `REBALANCE`) and places orders through adapter.
5. Engine returns normalized per-order results and overall status.
6. Notification service emits a post-execution summary (console/webhook mock).