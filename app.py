from ariadne import graphql_sync, make_executable_schema, load_schema_from_path, ObjectType
from ariadne import gql, QueryType
from starlette.responses import HTMLResponse
from datetime import datetime
from ariadne.scalars import ScalarType

# Define DateTime scalar
DateTimeScalar = ScalarType("DateTime")

@DateTimeScalar.serializer
def serialize_datetime(value):
    if isinstance(value, datetime):
        return value.isoformat()
    return value

@DateTimeScalar.value_parser
def parse_datetime_value(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

@DateTimeScalar.literal_parser
def parse_datetime_literal(ast):
    from graphql import value_from_ast
    return parse_datetime_value(value_from_ast(ast))
from starlette.applications import Starlette
from starlette.responses import HTMLResponse, JSONResponse
from starlette.routing import Route
from database import init_db
from resolvers import (
    resolve_ticket, resolve_agent, resolve_customer, resolve_tickets,
    resolve_agents, resolve_customers, resolve_categories,
    resolve_create_ticket, resolve_add_comment, resolve_assign_agent,
    resolve_update_ticket_status, resolve_customer_tickets,
    resolve_agent_assigned_tickets, resolve_agent_comments,
    resolve_ticket_customer, resolve_ticket_assigned_agent,
    resolve_ticket_comments, resolve_ticket_category,
    resolve_ticket_attachments, resolve_comment_ticket,
    resolve_comment_author, resolve_attachment_ticket,
    resolve_ticket_status, resolve_ticket_priority,
    resolve_comment_created_at, resolve_ticket_created_at,
    resolve_attachment_uploaded_at, resolve_comment_is_internal
)

# Load GraphQL schema from file
type_defs = load_schema_from_path("schema.graphql")

# Define resolvers
query = ObjectType("Query")
mutation = ObjectType("Mutation")

# Query resolvers
query.set_field("ticket", resolve_ticket)
query.set_field("agent", resolve_agent)
query.set_field("customer", resolve_customer)
query.set_field("tickets", resolve_tickets)
query.set_field("agents", resolve_agents)
query.set_field("customers", resolve_customers)
query.set_field("categories", resolve_categories)

# Mutation resolvers
mutation.set_field("createTicket", resolve_create_ticket)
mutation.set_field("addComment", resolve_add_comment)
mutation.set_field("assignAgent", resolve_assign_agent)
mutation.set_field("updateTicketStatus", resolve_update_ticket_status)

# Type resolvers for relationships
customer_type = ObjectType("Customer")
customer_type.set_field("tickets", resolve_customer_tickets)

agent_type = ObjectType("Agent")
agent_type.set_field("assignedTickets", resolve_agent_assigned_tickets)
agent_type.set_field("comments", resolve_agent_comments)

ticket_type = ObjectType("Ticket")
ticket_type.set_field("customer", resolve_ticket_customer)
ticket_type.set_field("assignedAgent", resolve_ticket_assigned_agent)
ticket_type.set_field("comments", resolve_ticket_comments)
ticket_type.set_field("category", resolve_ticket_category)
ticket_type.set_field("attachments", resolve_ticket_attachments)
ticket_type.set_field("status", resolve_ticket_status)
ticket_type.set_field("priority", resolve_ticket_priority)
ticket_type.set_field("createdAt", resolve_ticket_created_at)

comment_type = ObjectType("Comment")
comment_type.set_field("ticket", resolve_comment_ticket)
comment_type.set_field("author", resolve_comment_author)
comment_type.set_field("createdAt", resolve_comment_created_at)
comment_type.set_field("isInternal", resolve_comment_is_internal)

attachment_type = ObjectType("Attachment")
attachment_type.set_field("ticket", resolve_attachment_ticket)
attachment_type.set_field("uploadedAt", resolve_attachment_uploaded_at)

# Create executable schema
schema = make_executable_schema(
    type_defs, 
    query, 
    mutation,
    customer_type,
    agent_type,
    ticket_type,
    comment_type,
    attachment_type,
    DateTimeScalar
)

GRAPHQL_PLAYGROUND_HTML = """
<!DOCTYPE html>
<html>
<head>
  <meta charset=utf-8/>
  <title>GraphQL Playground</title>
  <link rel="stylesheet" href="//cdn.jsdelivr.net/npm/graphql-playground-react/build/static/css/index.css" />
  <link rel="shortcut icon" href="//cdn.jsdelivr.net/npm/graphql-playground-react/build/favicon.png" />
  <script src="//cdn.jsdelivr.net/npm/graphql-playground-react/build/static/js/middleware.js"></script>
</head>
<body>
  <div id="root">
    <style>
      body {
        background-color: rgb(23, 42, 58);
        font-family: Open Sans,sans-serif;
        height: 90vh;
      }
      #root {
        height: 100%;
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
      }
      .loading {
        font-size: 32px;
        color: rgba(255, 255, 255, .6);
        font-weight: 200;
      }
    </style>
    <div class="loading"> Loading
      <span class="message.sleeping">...</span>
    </div>
  </div>
  <script>window.addEventListener('load', function (event) {
      const options = {
        endpoint: '/graphql',
        subscriptionEndpoint: '/graphql'
      };
      GraphQLPlayground.init(document.getElementById('root'), options);
    });</script>
</body>
</html>
"""

async def graphql_playground(request):
    return HTMLResponse(GRAPHQL_PLAYGROUND_HTML)

async def graphql_handler(request):
    if request.method == "GET":
        return HTMLResponse(GRAPHQL_PLAYGROUND_HTML)
    elif request.method == "POST":
        data = await request.json()
        success, result = graphql_sync(
            schema,
            data,
            context_value={"request": request},
            debug=True
        )
        status_code = 200 if success else 400
        return JSONResponse(result, status_code=status_code)

routes = [
    Route('/graphql', graphql_handler, methods=['GET', 'POST']),
]

app = Starlette(debug=True, routes=routes)

if __name__ == "__main__":
    # Initialize the database
    init_db()
    print("Database initialized successfully!")
    
    # Run the ASGI app with uvicorn
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)