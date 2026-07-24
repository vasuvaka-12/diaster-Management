from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    mobile_number = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    blood_group = db.Column(db.String(10), default='O+')
    emergency_contact = db.Column(db.String(100), nullable=False)
    address = db.Column(db.Text, nullable=False)
    role = db.Column(db.String(50), default='civilian') # civilian, rescue_team, admin, volunteer
    mesh_node_id = db.Column(db.String(50), default='NODE-LCL-01')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'username': self.username,
            'email': self.email,
            'mobile_number': self.mobile_number,
            'blood_group': self.blood_group,
            'emergency_contact': self.emergency_contact,
            'address': self.address,
            'role': self.role,
            'mesh_node_id': self.mesh_node_id,
            'created_at': self.created_at.isoformat()
        }

class SOSAlert(db.Model):
    __tablename__ = 'sos_alerts'
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    emergency_type = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    gps_lat = db.Column(db.Float, default=28.6139)
    gps_lng = db.Column(db.Float, default=77.2090)
    date = db.Column(db.String(30), nullable=False)
    time = db.Column(db.String(30), nullable=False)
    priority = db.Column(db.String(30), default='Critical') # Critical, Medium, Low
    urgency = db.Column(db.String(30), default='CRITICAL')
    trapped_count = db.Column(db.Integer, default=1)
    status = db.Column(db.String(50), default='PENDING')
    assigned_team = db.Column(db.String(100), default='Unassigned')
    assigned_department = db.Column(db.String(100), default='Unassigned')
    remarks = db.Column(db.Text, nullable=True)
    relayed_by_node = db.Column(db.String(50), default='MESH-NODE-4')
    image_data = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_name': self.user_name,
            'emergency_type': self.emergency_type,
            'description': self.description,
            'location': self.location,
            'gps_lat': self.gps_lat,
            'gps_lng': self.gps_lng,
            'date': self.date,
            'time': self.time,
            'priority': self.priority,
            'urgency': self.urgency,
            'trapped_count': self.trapped_count,
            'status': self.status,
            'assigned_team': self.assigned_team,
            'assigned_department': self.assigned_department,
            'remarks': self.remarks,
            'relayed_by_node': self.relayed_by_node,
            'image_data': self.image_data,
            'timestamp': self.timestamp.isoformat()
        }




class ChatMessage(db.Model):
    __tablename__ = 'chat_messages'
    id = db.Column(db.Integer, primary_key=True)
    sender = db.Column(db.String(80), nullable=False)
    recipient = db.Column(db.String(80), default='BROADCAST')
    message = db.Column(db.Text, nullable=False)
    delivery_status = db.Column(db.String(20), default='SENT') # SENT, DELIVERED, READ
    lan_ip = db.Column(db.String(50), default='192.168.1.15')
    hops = db.Column(db.Integer, default=1)
    mesh_route = db.Column(db.String(200), default='NODE-A -> NODE-B -> NODE-C')
    signal_rssi = db.Column(db.Integer, default=-68)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'sender': self.sender,
            'recipient': self.recipient,
            'message': self.message,
            'delivery_status': self.delivery_status,
            'lan_ip': self.lan_ip,
            'hops': self.hops,
            'mesh_route': self.mesh_route,
            'signal_rssi': self.signal_rssi,
            'timestamp': self.timestamp.isoformat()
        }


class NodeLocation(db.Model):
    __tablename__ = 'node_locations'
    id = db.Column(db.Integer, primary_key=True)
    node_id = db.Column(db.String(50), unique=True, nullable=False)
    node_name = db.Column(db.String(100), nullable=False)
    battery_level = db.Column(db.Integer, default=85)
    status = db.Column(db.String(30), default='ONLINE')
    lat = db.Column(db.Float, nullable=False)
    lng = db.Column(db.Float, nullable=False)
    connected_peers = db.Column(db.Integer, default=4)
    last_ping = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'node_id': self.node_id,
            'node_name': self.node_name,
            'battery_level': self.battery_level,
            'status': self.status,
            'lat': self.lat,
            'lng': self.lng,
            'connected_peers': self.connected_peers,
            'last_ping': self.last_ping.isoformat()
        }

class RescueTeam(db.Model):
    __tablename__ = 'rescue_teams'
    id = db.Column(db.Integer, primary_key=True)
    team_name = db.Column(db.String(100), nullable=False)
    leader_name = db.Column(db.String(100), nullable=False)
    personnel_count = db.Column(db.Integer, default=5)
    assigned_sector = db.Column(db.String(100), default='Sector 1 - North Ridge')
    status = db.Column(db.String(50), default='STANDBY')
    contact_radio = db.Column(db.String(50), default='CH-4 (462.5625 MHz)')

    def to_dict(self):
        return {
            'id': self.id,
            'team_name': self.team_name,
            'leader_name': self.leader_name,
            'personnel_count': self.personnel_count,
            'assigned_sector': self.assigned_sector,
            'status': self.status,
            'contact_radio': self.contact_radio
        }

class Resource(db.Model):
    __tablename__ = 'resources'
    id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), default='Rations')
    quantity = db.Column(db.Integer, default=100)
    unit = db.Column(db.String(30), default='units')
    depot_location = db.Column(db.String(100), default='Central Relief Hub')
    status = db.Column(db.String(30), default='AVAILABLE')

    def to_dict(self):
        return {
            'id': self.id,
            'item_name': self.item_name,
            'category': self.category,
            'quantity': self.quantity,
            'unit': self.unit,
            'depot_location': self.depot_location,
            'status': self.status
        }

class Volunteer(db.Model):
    __tablename__ = 'volunteers'
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    skills = db.Column(db.String(200), default='First Aid, Search & Rescue')
    phone = db.Column(db.String(30))
    status = db.Column(db.String(30), default='ACTIVE')
    assigned_task = db.Column(db.String(200), default='Medical Triage Support')

    def to_dict(self):
        return {
            'id': self.id,
            'full_name': self.full_name,
            'skills': self.skills,
            'phone': self.phone,
            'status': self.status,
            'assigned_task': self.assigned_task
        }

class Notification(db.Model):
    __tablename__ = 'notifications'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text, nullable=False)
    alert_level = db.Column(db.String(30), default='WARNING')
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'message': self.message,
            'alert_level': self.alert_level,
            'timestamp': self.timestamp.isoformat()
        }

class Report(db.Model):
    __tablename__ = 'reports'
    id = db.Column(db.Integer, primary_key=True)
    report_title = db.Column(db.String(150), nullable=False)
    reporter = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    incident_type = db.Column(db.String(50), default='FLOODING')
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'report_title': self.report_title,
            'reporter': self.reporter,
            'description': self.description,
            'incident_type': self.incident_type,
            'timestamp': self.timestamp.isoformat()
        }

class MissingPerson(db.Model):
    __tablename__ = 'missing_persons'
    id = db.Column(db.Integer, primary_key=True)
    uid = db.Column(db.String(50), unique=True, nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    photo = db.Column(db.Text, nullable=True) # base64 image data
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    blood_group = db.Column(db.String(10), nullable=True)
    clothing_description = db.Column(db.String(200), nullable=False)
    height = db.Column(db.String(50), nullable=True)
    identification_marks = db.Column(db.String(200), nullable=True)
    last_seen_date = db.Column(db.String(30), nullable=False)
    last_seen_time = db.Column(db.String(30), nullable=False)
    last_seen_lat = db.Column(db.Float, nullable=True)
    last_seen_lng = db.Column(db.Float, nullable=True)
    last_seen_address = db.Column(db.String(200), nullable=False)
    contact_name = db.Column(db.String(100), nullable=False)
    contact_number = db.Column(db.String(30), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(30), default='Missing') # Missing, Found
    
    # Found Information (fields populated when person is found)
    found_location = db.Column(db.String(200), nullable=True)
    found_date = db.Column(db.String(30), nullable=True)
    found_time = db.Column(db.String(30), nullable=True)
    found_remarks = db.Column(db.Text, nullable=True)
    found_photo = db.Column(db.Text, nullable=True) # base64 image data
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'uid': self.uid,
            'full_name': self.full_name,
            'photo': self.photo,
            'age': self.age,
            'gender': self.gender,
            'blood_group': self.blood_group,
            'clothing_description': self.clothing_description,
            'height': self.height,
            'identification_marks': self.identification_marks,
            'last_seen_date': self.last_seen_date,
            'last_seen_time': self.last_seen_time,
            'last_seen_lat': self.last_seen_lat,
            'last_seen_lng': self.last_seen_lng,
            'last_seen_address': self.last_seen_address,
            'contact_name': self.contact_name,
            'contact_number': self.contact_number,
            'description': self.description,
            'status': self.status,
            'found_location': self.found_location,
            'found_date': self.found_date,
            'found_time': self.found_time,
            'found_remarks': self.found_remarks,
            'found_photo': self.found_photo,
            'created_at': self.created_at.isoformat()
        }
