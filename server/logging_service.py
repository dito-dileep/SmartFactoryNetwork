from server.database import log_event


def audit(username, event_type, message, severity='info'):
    log_event(username, event_type, message, severity)
