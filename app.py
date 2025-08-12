from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory store for demonstration
access_requests = {}
audit_logs = []

@app.route('/access', methods=['POST'])
def create_access():
    data = request.json
    req_id = str(len(access_requests) + 1)
    access_requests[req_id] = data
    audit_logs.append({'action': 'create', 'id': req_id, 'data': data})
    return jsonify({'id': req_id, 'status': 'created'}), 201

@app.route('/access/<req_id>', methods=['PUT'])
def update_access(req_id):
    if req_id not in access_requests:
        return jsonify({'error': 'Not found'}), 404
    data = request.json
    access_requests[req_id].update(data)
    audit_logs.append({'action': 'update', 'id': req_id, 'data': data})
    return jsonify({'id': req_id, 'status': 'updated'})

@app.route('/access/<req_id>', methods=['DELETE'])
def revoke_access(req_id):
    if req_id not in access_requests:
        return jsonify({'error': 'Not found'}), 404
    data = access_requests.pop(req_id)
    audit_logs.append({'action': 'revoke', 'id': req_id, 'data': data})
    return jsonify({'id': req_id, 'status': 'revoked'})

@app.route('/audit', methods=['GET'])
def get_audit():
    return jsonify(audit_logs)

if __name__ == '__main__':
    app.run(debug=True)