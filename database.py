from models import db, User, SOSAlert, ChatMessage, NodeLocation, RescueTeam, Resource, Volunteer, Notification, Report

def seed_database():
    if User.query.first():
        return # Database already seeded

    # Seed initial demo user with complete emergency profile fields
    admin_user = User(
        name='System Administrator',
        username='admin',
        email='admin@mesh.emergency',
        mobile_number='+1-800-555-0199',
        password_hash='admin123',
        blood_group='O+',
        emergency_contact='HQ Control Room (+1-800-555-0000)',
        address='Central Disaster Command Base, Sector 1',
        role='admin',
        mesh_node_id='NODE-ALPHA-HQ'
    )
    civilian_user = User(
        name='John Doe',
        username='johndoe',
        email='john@disaster.org',
        mobile_number='+1-555-0192',
        password_hash='user123',
        blood_group='A+',
        emergency_contact='Jane Doe (+1-555-0193)',
        address='42 Elm Street, Flood Sector 3',
        role='civilian',
        mesh_node_id='NODE-PORTABLE-42'
    )
    db.session.add_all([admin_user, civilian_user])

    # Seed Mesh Nodes
    nodes = [
        NodeLocation(node_id='NODE-ALPHA-HQ', node_name='Command Center HQ Relay', battery_level=98, status='ONLINE', lat=28.6139, lng=77.2090, connected_peers=8),
        NodeLocation(node_id='NODE-BRAVO-NORTH', node_name='North Sector Repeater 1', battery_level=84, status='ONLINE', lat=28.6250, lng=77.2150, connected_peers=5),
        NodeLocation(node_id='NODE-CHARLIE-EAST', node_name='East River Outpost', battery_level=62, status='DEGRADED', lat=28.6080, lng=77.2280, connected_peers=3),
        NodeLocation(node_id='NODE-DELTA-MOBILE', node_name='Mobile Rescue Unit #3', battery_level=91, status='ONLINE', lat=28.6010, lng=77.1950, connected_peers=6),
        NodeLocation(node_id='NODE-ECHO-SOUTH', node_name='South Shelter Mesh Node', battery_level=45, status='ONLINE', lat=28.5900, lng=77.2050, connected_peers=4)
    ]
    db.session.add_all(nodes)

    # Seed SOS Alerts
    sos_alerts = [
        SOSAlert(user_name='Elena Rostova', emergency_type='Flood', description='Water level rising rapidly over 2nd floor balcony.', location='Bridge 4, Sector B', gps_lat=28.6180, gps_lng=77.2210, date='2026-07-21', time='18:15:00', priority='Critical', urgency='CRITICAL', trapped_count=3, status='PENDING', assigned_team='Alpha Emergency Response', relayed_by_node='NODE-CHARLIE-EAST'),
        SOSAlert(user_name='Mark Spencer', emergency_type='Medical Emergency', description='Severe injury needing immediate insulin & wound care.', location='Community Hall Roof', gps_lat=28.5950, gps_lng=77.1980, date='2026-07-21', time='17:40:00', priority='Medium', urgency='HIGH', trapped_count=7, status='DISPATCHED', assigned_team='Bravo Water Rescue', relayed_by_node='NODE-ECHO-SOUTH'),
        SOSAlert(user_name='Sarah Connor', emergency_type='Building Collapse', description='Partial wall collapse in residential block.', location='Market Square Apt 3', gps_lat=28.6210, gps_lng=77.2030, date='2026-07-21', time='16:10:00', priority='Low', urgency='MEDIUM', trapped_count=2, status='COMPLETED', assigned_team='Charlie Medical Evac', relayed_by_node='NODE-BRAVO-NORTH')
    ]
    db.session.add_all(sos_alerts)




    # Seed Chat Messages
    messages = [
        ChatMessage(sender='Command HQ', recipient='BROADCAST', message='ATTENTION: Water levels rising near East River. All units route traffic via Node-Bravo.', delivery_status='READ', lan_ip='192.168.1.1', hops=1, mesh_route='NODE-ALPHA-HQ -> BROADCAST', signal_rssi=-52),
        ChatMessage(sender='Rescue Unit 3', recipient='Command HQ', message='Team Bravo reached Sector 4. Rescuing 3 civilians.', delivery_status='DELIVERED', lan_ip='192.168.1.45', hops=2, mesh_route='NODE-DELTA-MOBILE -> NODE-BRAVO-NORTH -> NODE-ALPHA-HQ', signal_rssi=-71),
        ChatMessage(sender='John Doe', recipient='Rescue Unit 3', message='Need immediate first aid assistance at Shelter #2.', delivery_status='SENT', lan_ip='192.168.1.102', hops=3, mesh_route='NODE-PORTABLE-42 -> NODE-ECHO-SOUTH -> NODE-DELTA-MOBILE', signal_rssi=-84)
    ]
    db.session.add_all(messages)


    # Seed Rescue Teams
    teams = [
        RescueTeam(team_name='Alpha Emergency Response', leader_name='Capt. Robert Vance', personnel_count=8, assigned_sector='Sector 1 - North Bridge', status='DEPLOYED', contact_radio='FREQ-462.562'),
        RescueTeam(team_name='Bravo Water Rescue', leader_name='Lt. Maria Garcia', personnel_count=6, assigned_sector='Sector 3 - East Riverbank', status='DEPLOYED', contact_radio='FREQ-462.587'),
        RescueTeam(team_name='Charlie Medical Evac', leader_name='Dr. Alan Grant', personnel_count=4, assigned_sector='Base Command Shelter', status='STANDBY', contact_radio='FREQ-462.612')
    ]
    db.session.add_all(teams)

    # Seed Resources
    resources = [
        Resource(item_name='Portable Clean Water Packs (5L)', category='Water', quantity=450, unit='packs', depot_location='Depot A - Central Base', status='AVAILABLE'),
        Resource(item_name='Emergency MRE Food Rations', category='Rations', quantity=1200, unit='boxes', depot_location='Depot A - Central Base', status='AVAILABLE'),
        Resource(item_name='Trauma & First Aid Kits', category='Medical', quantity=35, unit='kits', depot_location='Depot B - North Hub', status='CRITICAL'),
        Resource(item_name='Satellite Mesh Transceivers', category='Power', quantity=12, unit='units', depot_location='Tech Center', status='AVAILABLE')
    ]
    db.session.add_all(resources)

    # Seed Volunteers
    volunteers = [
        Volunteer(full_name='Dr. Samira Khan', skills='Trauma Care, Surgery, Triage', phone='+1-555-0144', status='ACTIVE', assigned_task='Triage Tent Lead'),
        Volunteer(full_name='Vikram Singh', skills='Ham Radio Operator, Mesh Setup', phone='+1-555-0899', status='ON_ASSIGNMENT', assigned_task='Deploying Node-Foxtrot'),
        Volunteer(full_name='Rachel Green', skills='Logistics, Water Distribution', phone='+1-555-0722', status='ACTIVE', assigned_task='Food & Water Dispatch')
    ]
    db.session.add_all(volunteers)

    # Seed Notifications
    notifications = [
        Notification(title='FLASH FLOOD WARNING', message='Dam discharge reported upstream. Evacuate low-lying areas in Sector 2 immediately.', alert_level='DANGER'),
        Notification(title='Mesh Network Online', message='Offline mesh nodes 1 through 5 fully operational. Radio relays synchronized.', alert_level='INFO'),
        Notification(title='Rations Distribution Active', message='Relief supplies available at Central Base Camp.', alert_level='WARNING')
    ]
    db.session.add_all(notifications)

    # Seed Reports
    reports = [
        Report(report_title='Bridge 4 Structural Damage', reporter='Officer Davis', description='East side of Bridge 4 shows structural weakness after heavy flood currents.', incident_type='INFRASTRUCTURE'),
        Report(report_title='Substation Power Outage', reporter='Eng. Michael', description='Grid power completely lost in North sector. Backup mesh nodes running on solar battery.', incident_type='POWER_FAILURE')
    ]
    db.session.add_all(reports)

    db.session.commit()
