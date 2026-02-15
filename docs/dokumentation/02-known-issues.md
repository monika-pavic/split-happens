# Known Issues

## Frontend

- **Individual Person view currently not fully functional**  
  The view for displaying an individual person is currently under development and not fully functional.

- **Change password not yet implemented**  
  The functionality to change a user's password is planned but not yet implemented.  
  There is currently no dedicated backend endpoint available.

- **Change email not yet supported**  
  Changing the email address is currently not supported, as no backend endpoint exists yet.

- **No role management within groups**  
  Groups currently do not support a role or permission system (e.g., admin, member).  
  All group members have equal permissions.

- **Limited user feedback for certain actions**  
  Some actions could provide more detailed or user-friendly feedback messages.

- **Basic session handling**  
  Session and token handling works as intended, but edge cases (e.g., expired tokens) could be handled more gracefully.

- **No pagination implemented yet**  
  Transactions and group-related data are currently loaded without pagination.  
  For larger datasets, this could be optimized in the future.

- **Frontend validation could be extended**  
  Most validations are handled reliably in the backend.  
  Additional frontend validation could further improve user experience.

- **UI optimization potential**  
  The UI is fully functional, but there is room for further UX and responsiveness improvements.
