import os

# Render deployment requires PORT environment variable
port = int(os.environ.get('PORT', 5000))

if __name__ == '__main__':
    from app import create_app
    from socket_instance import socketio
    app = create_app()
    socketio.run(app, host='0.0.0.0', port=port, allow_unsafe_werkzeug=True)
