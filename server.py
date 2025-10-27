from mcp.server.fastmcp import FastMCP
from hrms import *
from utlis import seed_services
from typing import List,Dict,Optional
from Email import EmailSender
import os
from dotenv import load_dotenv

_=load_dotenv()

Email_sender = EmailSender(
        smtp_server="smtp.gmail.com",
        port=587,
        username=os.getenv("CB_EMAIL"),
        password=os.getenv("B_EMAIL_PWD"),
        use_tls=True
    )

mcp= FastMCP('atliq-hr-assist')

employee_manager = EmployeeManager()
leave_manager = LeaveManager()
ticket_manager = TicketManager()
meeting_manager = MeetingManager()

seed_services(employee_manager,leave_manager,meeting_manager,ticket_manager)


@mcp.tool()
def add_employee(emp_name: str,manager_id:str,email_id:str) -> str:

    """
    Add a new employee to the HRMS system.
    :param emp_name: Employee name
    :param manager_id: Manager Id (optional)
    :return: Confirmation message
    """
    emp = EmployeeCreate(
        emp_id = employee_manager.get_next_emp_id(),
        name=emp_name,
        manager_id = manager_id,
        email = email_id
    )

    employee_manager.add_employee(emp)
    return f'Employee {emp_name} added successfully.'

@mcp.tool()

def get_employee_detail(name:str)->Dict[str,str]:
    """
    Get employee details by name.
    :param name: Name of the employee
    :return: Employee ID and manager id
    """

    matches = employee_manager.search_employee_by_name(name)
    if len(matches)==0:
        raise ValueError(f"No employee found matching '{name}'.")

    emp_id = matches[0]
    return employee_manager.get_employee_details(emp_id)

@mcp.tool()
def send_email(subject:str,body:str,email_sender:List[str]):
      Email_sender.send_email(
         subject=subject,
         body=body,
         to_emails=email_sender,
         from_email =email_sender.username

      )
      return 'Email sent successfully'

@mcp.tool()
def create_ticket(emp_id:str,item:str,reason:str)-> str:
    ticket_req = TicketCreate(
        emp_id=emp_id,
        item=item,
        reason=reason

    )
    return ticket_manager.create_ticket(ticket_req)

@mcp.tool()
def update_ticket_status(ticket_id:str,status:str)-> str:
    """
    Update status of a ticket.
    :param ticket_id:ticket ID
    :param status: new status of ticket
    :return: confirmation message
    """
    ticket_status_update = TicketStatusUpdate(status=status)
    return ticket_manager.update_ticket_status(ticket_status_update,ticket_id)

@mcp.tool()
def list_tickets(employee_id:str,status:str)-> str:
    """
    List tickets for an employee with optional filter.
    :param employee_id:Employee ID
    :param status:ticket status[optional]
    :return:List of tickets
    """
    return ticket_manager.list_tickets(employee_id=employee_id,status=status)

@mcp.tool()
def schedule_meeting(employee_id:str,meeting_datetime:datetime,topic:str)-> str:
    """
    schedule a meeting for an employee
    :param employee_id: employee ID
    :param meeting_datetime: date and time of meeting
    :param topic: topic of meeting
    :return: Confirmation message
    """
    meeting_req=MeetingCreate(
        emp_id=employee_id,
        meeting_dt=meeting_datetime,
        topic=topic
    )
    return meeting_manager.schedule_meeting(meeting_req)

@mcp.tool()
def get_meeting(employee_id:str)->str:
    """
    Get the list of meeting schedules for an employee
    :param employee_id: employee ID
    :return: list of meeting
    """
    return meeting_manager.get_meetings(employee_id)

@mcp.tool()
def cancel_meeting(employee_id:str,meeting_datetime:datetime,topic:str)-> str:
    """
    Cancel meeting for an employee
    :param employee_id: employee ID
    :param meeting_datetime: date and time of meeting
    :param topic: topic of meeting
    :return: confirmation message
    """
    meeting_req=MeetingCancelRequest(
        emp_id=employee_id,
        meeting_dt=meeting_datetime,
        topic=topic
    )
    return meeting_manager.cancel_meeting(meeting_req)
@mcp.tool()
def get_employee_leave_balance(emp_id:str)->str:
    """
    Get employee leave balance for an employee.
    :param emp_id: employee ID
    :return: Leave balance message
    """
    return leave_manager.get_leave_balance(emp_id)

@mcp.tool()
def apply_leave(emp_id:str,leave_dates:list)->str:
    """
    Apply a leave to an employee.
    :param emp_id: employee ID
    :param leave_dates: list of leave dates
    :return: Leave application status message
    """
    req = LeaveApplyRequest(emp_id=emp_id,leave_dates=leave_dates)
    return leave_manager.apply_leave(req)

@mcp.tool()
def get_leave_history(emp_id:str)->str:
    """
    Get leave history for an employee.
    :param emp_id: employee ID
    :return: Leave history message
    """
    return leave_manager.get_leave_history(emp_id)

@mcp.prompt('on board new employee')
def onboard_new_employee(employee_name:str,manager_name:str):
    return f"""
    Onboard a new employee with the following details:
    - Name:{employee_name}
    - manager Name:{manager_name}
    Steps to follow:
    - Add the employee to the HRMS system.
    - Send a welcome email to the employee with their login credentials. (Format : employee_name@atliq.com) 
    - Notify the manager about the new employee's onboarding
    - Raise tickets for a new laptop,id card,and other necessary equipments.
    """

if __name__ == '__main__':
    mcp.run(transport='stdio')
