from database import init_db, SessionLocal
from models import Customer, Agent, Category, Ticket, Comment, Attachment

def populate_database():
    # Initialize the database
    init_db()
    
    # Create a session
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(Customer).count() > 0:
            print("Database already populated. Skipping.")
            return
            
        # Create sample customers
        customer1 = Customer(name="John Doe", email="john.doe@example.com", company="ABC Corp")
        customer2 = Customer(name="Jane Smith", email="jane.smith@example.com", company="XYZ Inc")
        db.add_all([customer1, customer2])
        db.commit()
        
        # Create sample agents
        agent1 = Agent(name="Alice Johnson", email="alice.johnson@example.com", team="Support", availability="available")
        agent2 = Agent(name="Bob Wilson", email="bob.wilson@example.com", team="Technical", availability="busy")
        db.add_all([agent1, agent2])
        db.commit()
        
        # Create sample categories
        category1 = Category(name="Account Access", description="Issues related to account access and login")
        category2 = Category(name="Billing", description="Billing and payment related issues")
        category3 = Category(name="Technical Support", description="Technical issues and bugs")
        db.add_all([category1, category2, category3])
        db.commit()
        
        # Create sample tickets
        ticket1 = Ticket(
            subject="Cannot access account",
            description="Getting error 403 when trying to log in",
            priority="high",
            customer_id=customer1.id,
            category_id=category1.id,
            status="open"
        )
        
        ticket2 = Ticket(
            subject="Payment not processed",
            description="My payment was declined but money was deducted from my account",
            priority="medium",
            customer_id=customer2.id,
            category_id=category2.id,
            status="in_progress"
        )
        
        ticket3 = Ticket(
            subject="App crashes on startup",
            description="Application crashes immediately after opening",
            priority="urgent",
            customer_id=customer1.id,
            category_id=category3.id,
            status="resolved",
            assigned_to=agent1.id
        )
        
        db.add_all([ticket1, ticket2, ticket3])
        db.commit()
        
        # Create sample comments
        comment1 = Comment(
            ticket_id=ticket1.id,
            author_id=agent1.id,
            content="Thanks for reporting this issue. Looking into it now.",
            is_internal=False
        )
        
        comment2 = Comment(
            ticket_id=ticket1.id,
            author_id=agent1.id,
            content="Found the issue. It seems to be related to a recent security update.",
            is_internal=True
        )
        
        comment3 = Comment(
            ticket_id=ticket1.id,
            author_id=agent1.id,
            content="Issue resolved. Please try logging in again.",
            is_internal=False
        )
        
        db.add_all([comment1, comment2, comment3])
        db.commit()
        
        # Create sample attachments
        attachment1 = Attachment(
            ticket_id=ticket1.id,
            filename="error_screenshot.png",
            file_url="/uploads/error_screenshot.png"
        )
        
        attachment2 = Attachment(
            ticket_id=ticket2.id,
            filename="payment_receipt.pdf",
            file_url="/uploads/payment_receipt.pdf"
        )
        
        db.add_all([attachment1, attachment2])
        db.commit()
        
        print("Database populated successfully with sample data!")
        
    except Exception as e:
        print(f"Error populating database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    populate_database()