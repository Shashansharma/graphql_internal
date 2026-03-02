import requests
import json

# Define the GraphQL endpoint
GRAPHQL_ENDPOINT = "http://localhost:8001/graphql"

def run_query(query, variables=None):
    """Helper function to run a GraphQL query"""
    headers = {
        "Content-Type": "application/json"
    }
    
    payload = {
        "query": query,
        "variables": variables
    }
    
    response = requests.post(GRAPHQL_ENDPOINT, headers=headers, json=payload)
    return response.json()

# Test Query 1: Get ticket with comments
print("Test Query 1: Get ticket with comments")
query1 = """
query {
  ticket(id: "1") {
    subject
    status
    priority
    customer { 
      name 
    }
    comments {
      author { 
        name 
      }
      content
      isInternal
    }
  }
}
"""

result1 = run_query(query1)
print(json.dumps(result1, indent=2))

# Test Query 2: Get agent's tickets
print("\nTest Query 2: Get agent's tickets")
query2 = """
query {
  agent(id: "1") {
    name
    assignedTickets {
      subject
      status
      priority
    }
  }
}
"""

result2 = run_query(query2)
print(json.dumps(result2, indent=2))

# Test Query 3: Get tickets by status
print("\nTest Query 3: Get tickets by status")
query3 = """
query {
  tickets(status: OPEN) {
    subject
    priority
    customer { 
      name 
    }
  }
}
"""

result3 = run_query(query3)
print(json.dumps(result3, indent=2))

# Test Mutation 1: Create ticket
print("\nTest Mutation 1: Create ticket")
mutation1 = """
mutation {
  createTicket(input: {
    subject: "Cannot access account"
    description: "Getting error 403"
    priority: HIGH
    customerId: "1"
  }) {
    ticket {
      id
      status
    }
    errors
  }
}
"""

result4 = run_query(mutation1)
print(json.dumps(result4, indent=2))

# Test Mutation 2: Add comment
print("\nTest Mutation 2: Add comment")
mutation2 = """
mutation {
  addComment(input: {
    ticketId: "1"
    authorId: "1"
    content: "Looking into this issue"
    isInternal: false
  }) {
    comment {
      id
      createdAt
    }
    errors
  }
}
"""

result5 = run_query(mutation2)
print(json.dumps(result5, indent=2))