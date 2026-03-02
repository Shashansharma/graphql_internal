from models import Customer, Agent, Category, Ticket, Comment, Attachment
from database import SessionLocal
from datetime import datetime

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Query resolvers
def resolve_ticket(_, info, id):
    db = next(get_db())
    ticket = db.query(Ticket).filter(Ticket.id == id).first()
    return ticket

# Custom property getters to handle enum conversion
def get_ticket_status(ticket):
    return ticket.status.upper() if ticket.status else None

def get_ticket_priority(ticket):
    return ticket.priority.upper() if ticket.priority else None

def resolve_agent(_, info, id):
    db = next(get_db())
    agent = db.query(Agent).filter(Agent.id == id).first()
    return agent

def resolve_customer(_, info, id):
    db = next(get_db())
    customer = db.query(Customer).filter(Customer.id == id).first()
    return customer

def resolve_tickets(_, info, status=None):
    db = next(get_db())
    if status:
        tickets = db.query(Ticket).filter(Ticket.status == status.lower()).all()
    else:
        tickets = db.query(Ticket).all()
    return tickets

def resolve_agents(_, info):
    db = next(get_db())
    agents = db.query(Agent).all()
    return agents

def resolve_customers(_, info):
    db = next(get_db())
    customers = db.query(Customer).all()
    return customers

def resolve_categories(_, info):
    db = next(get_db())
    categories = db.query(Category).all()
    return categories

# Mutation resolvers
def resolve_create_ticket(_, info, input):
    db = next(get_db())
    try:
        ticket = Ticket(
            subject=input['subject'],
            description=input['description'],
            priority=input['priority'].lower(),
            customer_id=input['customerId'],
            status='open',
            category_id=input.get('categoryId')
        )
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        
        return {'ticket': ticket, 'errors': []}
    except Exception as e:
        db.rollback()
        return {'ticket': None, 'errors': [str(e)]}

def resolve_add_comment(_, info, input):
    db = next(get_db())
    try:
        comment = Comment(
            ticket_id=input['ticketId'],
            author_id=input['authorId'],
            content=input['content'],
            is_internal=input['isInternal']
        )
        db.add(comment)
        db.commit()
        db.refresh(comment)
        
        return {'comment': comment, 'errors': []}
    except Exception as e:
        db.rollback()
        return {'comment': None, 'errors': [str(e)]}

def resolve_assign_agent(_, info, input):
    db = next(get_db())
    try:
        ticket = db.query(Ticket).filter(Ticket.id == input['ticketId']).first()
        if ticket:
            ticket.assigned_to = input['agentId']
            db.commit()
            db.refresh(ticket)
            
            return {'ticket': ticket, 'errors': []}
        else:
            return {'ticket': None, 'errors': ['Ticket not found']}
    except Exception as e:
        db.rollback()
        return {'ticket': None, 'errors': [str(e)]}

def resolve_update_ticket_status(_, info, input):
    db = next(get_db())
    try:
        ticket = db.query(Ticket).filter(Ticket.id == input['ticketId']).first()
        if ticket:
            ticket.status = input['status'].lower()
            db.commit()
            db.refresh(ticket)
            
            return {'ticket': ticket, 'errors': []}
        else:
            return {'ticket': None, 'errors': ['Ticket not found']}
    except Exception as e:
        db.rollback()
        return {'ticket': None, 'errors': [str(e)]}

# Type resolvers for relationships
def resolve_customer_tickets(customer, info):
    db = next(get_db())
    tickets = db.query(Ticket).filter(Ticket.customer_id == customer.id).all()
    return tickets

def resolve_agent_assigned_tickets(agent, info):
    db = next(get_db())
    tickets = db.query(Ticket).filter(Ticket.assigned_to == agent.id).all()
    return tickets

def resolve_agent_comments(agent, info):
    db = next(get_db())
    comments = db.query(Comment).filter(Comment.author_id == agent.id).all()
    return comments

def resolve_ticket_customer(ticket, info):
    db = next(get_db())
    customer = db.query(Customer).filter(Customer.id == ticket.customer_id).first()
    return customer

def resolve_ticket_assigned_agent(ticket, info):
    if ticket.assigned_to:
        db = next(get_db())
        agent = db.query(Agent).filter(Agent.id == ticket.assigned_to).first()
        return agent
    return None

def resolve_ticket_comments(ticket, info):
    db = next(get_db())
    comments = db.query(Comment).filter(Comment.ticket_id == ticket.id).all()
    return comments

def resolve_ticket_category(ticket, info):
    if ticket.category_id:
        db = next(get_db())
        category = db.query(Category).filter(Category.id == ticket.category_id).first()
        return category
    return None

def resolve_ticket_attachments(ticket, info):
    db = next(get_db())
    attachments = db.query(Attachment).filter(Attachment.ticket_id == ticket.id).all()
    return attachments

def resolve_comment_ticket(comment, info):
    db = next(get_db())
    ticket = db.query(Ticket).filter(Ticket.id == comment.ticket_id).first()
    return ticket

def resolve_comment_author(comment, info):
    db = next(get_db())
    agent = db.query(Agent).filter(Agent.id == comment.author_id).first()
    return agent

def resolve_attachment_ticket(attachment, info):
    db = next(get_db())
    ticket = db.query(Ticket).filter(Ticket.id == attachment.ticket_id).first()
    return ticket

# Property resolvers for enum conversion
def resolve_ticket_status(ticket, info):
    return ticket.status.upper() if ticket.status else None

def resolve_ticket_priority(ticket, info):
    return ticket.priority.upper() if ticket.priority else None

def resolve_comment_created_at(comment, info):
    return comment.created_at

def resolve_comment_is_internal(comment, info):
    return comment.is_internal

def resolve_ticket_created_at(ticket, info):
    return ticket.created_at

def resolve_attachment_uploaded_at(attachment, info):
    return attachment.uploaded_at