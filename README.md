### 🧠 Atliq HR Assist — AI-Powered HR Automation System
This project is an intelligent HR management assistant powered by FastMCP, designed to automate employee management, leave tracking, meeting scheduling, ticket handling, and email communication.

It acts as a backend service (or agent) for HR operations — helping HR teams manage employees efficiently using modular, extendable tools.

![HRMS](hrms.png)

### 🚀 Features

👨‍💼 Employee Management – Add and fetch employee details easily

📨 Email Automation – Send automated HR emails using Gmail SMTP

🎟️ Ticket Management – Create and update employee support tickets

📅 Meeting Scheduling – Schedule and cancel meetings

🏖️ Leave Management – Apply and track employee leaves

⚙️ MCP Integration – Uses FastMCP to expose HR functions as callable tools

## Tech Stack

Programming Language	

Core Framework	FastMCP

Database Layer	Custom HRMS Modules (EmployeeManager, LeaveManager, etc.)

Email Service	SMTP (via Gmail)

Environment Variables	python-dotenv

## 🧠 How It Works
 1️⃣ Initialize System Components
 -> The script loads environment variables, initializes the email sender, and seeds HRMS services (employee, leave, meeting, ticket managers).

2️⃣ Define MCP Tools
Each HR function is wrapped with @mcp.tool() — making it callable from external applications or chat interfaces.
Example tools:
add_employee() – Add new employee
get_employee_detail() – Fetch employee info
create_ticket() – Create IT or HR ticket
apply_leave() – Apply leave
schedule_meeting() – Schedule meetings

3️⃣ MCP Prompt
A specialized prompt is registered with:
@mcp.prompt('on board new employee')
This defines step-by-step onboarding instructions for new employees.

4️⃣ Run the Server
The MCP agent runs over standard I/O:
if __name__ == '__main__':
    mcp.run(transport='stdio')
