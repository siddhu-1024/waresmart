# 📦 WareSmart - Smart Warehouse Operations & AI Fulfillment System

WareSmart is not just another basic CRUD warehouse management system. It is an **intelligent decision-making platform** that actively analyzes operational bottlenecks, inventory shortages, and order priorities to recommend the best next actions in real-time. 

Built specifically for the Hackathon to demonstrate how AI can optimize the complete order fulfillment lifecycle.

## 🚀 Core Features (The Smart Engine)

* **🧠 AI Inventory Allocation:** Automatically resolves conflicts when multiple orders request the same low-stock SKU by analyzing SLA constraints and business priority.
* **📦 Packing Bottleneck Detection:** Actively monitors packing station utilization (e.g., Station 02 at 96% vs Station 03 at 15%) and executes smart rerouting to balance workload.
* **⚡ Smart Order Prioritization:** Auto-assigns Priority (CRITICAL, HIGH, MEDIUM, NORMAL) based on delivery deadlines, stock risk, and VIP status.
* **🚨 Automated Exception Handling:** Standardized workflow (Exception → Decision → Resolution) for handling failed quality checks, missing items, and delayed dispatches.
* **📊 Live Analytics Dashboard:** Visualizes fulfillment rates, workload distribution, and active alerts using Chart.js.

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Database:** SQLite (Auto-seeds with realistic hackathon demo scenarios on startup)
* **Frontend:** HTML5, Tailwind CSS (CDN), JavaScript, Jinja2 Templates
* **Architecture:** Monolith, Server-Side Rendering (SSR)

## ⚙️ How to Run Locally

It takes less than a minute to get WareSmart running on your local machine.

1. Clone the repository:
   ```bash
   git clone [https://github.com/siddhu-1024/waresmart.git](https://github.com/siddhu-1024/waresmart.git)
