
# Session Persistence Test

## Objective

Verify that conversation history is saved and restored across application restarts.

## Test Procedure

1. Start the application using `python -m src.main`.
2. Enter the authorized user ID `demo-user`.
3. Ask: Explain AWS EC2.
4. Exit the application.
5. Copy the displayed session ID.
6. Restart the application.
7. Enter `demo-user`.
8. Paste the previous session ID.
9. Verify that the previous conversation is restored.

## Expected Result

The application displays:

Previous conversation restored successfully.

The SQLite database stores session information, conversation messages, and token usage.

## Database

`data/sessions.db`