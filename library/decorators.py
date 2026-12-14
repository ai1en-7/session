import functools

from flask import session, redirect, url_for

def guest(view):
    @functools.wraps(view)
    def wrapper(*args, **kwargs):
        if 'user_id' in session:
            return redirect(url_for('index'))
        return view(*args, **kwargs)
    return wrapper

def login_req(view):
    @functools.wraps(view)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return view(*args, **kwargs)
    return wrapper