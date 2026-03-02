# GraphQL Queries and Mutations for Support Ticket System

## Queries

### Get ticket with comments
```graphql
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
```

### Get agent's tickets
```graphql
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
```

### Get tickets by status
```graphql
query {
  tickets(status: OPEN) {
    subject
    priority
    customer { 
      name 
    }
  }
}
```

### Get all agents
```graphql
query {
  agents {
    id
    name
    email
    team
    availability
    assignedTickets {
      id
      subject
      status
      priority
    }
  }
}
```

### Get all customers
```graphql
query {
  customers {
    id
    name
    email
    company
    tickets {
      id
      subject
      status
      priority
    }
  }
}
```

### Get all categories
```graphql
query {
  categories {
    id
    name
    description
    tickets {
      id
      subject
    }
  }
}
```

## Mutations

### Create ticket
```graphql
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
```

### Add comment
```graphql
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
```

### Assign agent to ticket
```graphql
mutation {
  assignAgent(input: {
    ticketId: "1"
    agentId: "1"
  }) {
    ticket {
      id
      assignedAgent {
        name
      }
    }
    errors
  }
}
```

### Update ticket status
```graphql
mutation {
  updateTicketStatus(input: {
    ticketId: "1"
    status: RESOLVED
  }) {
    ticket {
      id
      status
    }
    errors
  }
}
```

### Get ticket with all related data
```graphql
query {
  ticket(id: "1") {
    id
    subject
    description
    status
    priority
    createdAt
    customer {
      id
      name
      email
      company
    }
    assignedAgent {
      id
      name
      email
      team
    }
    category {
      id
      name
      description
    }
    comments {
      id
      content
      createdAt
      isInternal
      author {
        name
      }
    }
    attachments {
      id
      filename
      fileUrl
      uploadedAt
    }
  }
}
```

### Get customer with all tickets
```graphql
query {
  customer(id: "1") {
    id
    name
    email
    company
    tickets {
      id
      subject
      description
      status
      priority
      createdAt
      assignedAgent {
        name
        team
      }
      comments {
        content
        isInternal
        createdAt
        author {
          name
        }
      }
    }
  }
}
```

### Get tickets by priority
```graphql
query {
  tickets(priority: HIGH) {
    id
    subject
    status
    priority
    customer {
      name
    }
    assignedAgent {
      name
    }
    createdAt
  }
}
```