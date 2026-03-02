from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Customer(Base):
    __tablename__ = 'customers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    company = Column(String(100))
    
    # Relationship
    tickets = relationship("Ticket", back_populates="customer")

class Agent(Base):
    __tablename__ = 'agents'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    team = Column(String(50))
    availability = Column(String(20), default='available')  # available, busy, offline
    
    # Relationships
    assigned_tickets = relationship("Ticket", back_populates="assigned_agent")
    comments = relationship("Comment", back_populates="author")

class Category(Base):
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)
    description = Column(Text)
    
    # Relationship
    tickets = relationship("Ticket", back_populates="category")

class Ticket(Base):
    __tablename__ = 'tickets'
    
    id = Column(Integer, primary_key=True)
    subject = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String(20), default='open')  # open, in_progress, resolved, closed
    priority = Column(String(10), default='medium')  # low, medium, high, urgent
    customer_id = Column(Integer, ForeignKey('customers.id'), nullable=False)
    assigned_to = Column(Integer, ForeignKey('agents.id'), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    
    # Relationships
    customer = relationship("Customer", back_populates="tickets")
    assigned_agent = relationship("Agent", back_populates="assigned_tickets")
    comments = relationship("Comment", back_populates="ticket")
    category = relationship("Category", back_populates="tickets")
    attachments = relationship("Attachment", back_populates="ticket")

class Comment(Base):
    __tablename__ = 'comments'
    
    id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey('tickets.id'), nullable=False)
    author_id = Column(Integer, ForeignKey('agents.id'), nullable=False)  # Could be agent or customer
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_internal = Column(Boolean, default=False)  # True if internal note, False if customer-facing
    
    # Relationships
    ticket = relationship("Ticket", back_populates="comments")
    author = relationship("Agent", back_populates="comments")

class Attachment(Base):
    __tablename__ = 'attachments'
    
    id = Column(Integer, primary_key=True)
    ticket_id = Column(Integer, ForeignKey('tickets.id'), nullable=False)
    filename = Column(String(200), nullable=False)
    file_url = Column(String(500), nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    ticket = relationship("Ticket", back_populates="attachments")