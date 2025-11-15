// classroom_screen.dart
import 'package:flutter/material.dart';
import 'package:cloud_firestore/cloud_firestore.dart';

class ClassroomScreen extends StatefulWidget {
  final String department;
  const ClassroomScreen({Key? key, required this.department}) : super(key: key);

  @override
  State<ClassroomScreen> createState() => _ClassroomScreenState();
}

class _ClassroomScreenState extends State<ClassroomScreen> {
  String filter = "All"; // "All", "Vacant", "Occupied"

  Query getQuery() {
    Query query = FirebaseFirestore.instance
        .collection('departments')
        .doc(widget.department)
        .collection('classrooms');

    if (filter == "Vacant") query = query.where('status', isEqualTo: "Vacant");
    if (filter == "Occupied") query = query.where('status', isEqualTo: "Occupied");

    return query;
  }

  Future<void> _addClassroomDialog() async {
    String name = '';
    await showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text("Add Classroom"),
        content: TextField(
          decoration: const InputDecoration(labelText: "Classroom Name"),
          onChanged: (val) => name = val,
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context), child: const Text("Cancel")),
          ElevatedButton(
            onPressed: () async {
              if (name.isNotEmpty) {
                await FirebaseFirestore.instance
                    .collection('departments')
                    .doc(widget.department)
                    .collection('classrooms')
                    .doc(name)
                    .set({'name': name, 'status': 'Vacant'});
                Navigator.pop(context);
              }
            },
            child: const Text("Add"),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text("Classrooms - ${widget.department}"),
        backgroundColor: Colors.indigo,
      ),
      body: Column(
        children: [
          const SizedBox(height: 10),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            children: ["All", "Vacant", "Occupied"].map((f) {
              final isSelected = filter == f;
              return ElevatedButton(
                style: ElevatedButton.styleFrom(
                  backgroundColor: isSelected ? Colors.indigo : Colors.grey,
                ),
                onPressed: () => setState(() => filter = f),
                child: Text(f),
              );
            }).toList(),
          ),
          const SizedBox(height: 10),
          Expanded(
            child: StreamBuilder<QuerySnapshot>(
              stream: getQuery().snapshots(),
              builder: (context, snapshot) {
                if (snapshot.connectionState == ConnectionState.waiting) {
                  return const Center(child: CircularProgressIndicator());
                }
                if (snapshot.hasError) {
                  return Center(child: Text("Error: ${snapshot.error}"));
                }
                if (!snapshot.hasData || snapshot.data!.docs.isEmpty) {
                  return const Center(child: Text("No classrooms found."));
                }

                final rooms = snapshot.data!.docs;
                return ListView.builder(
                  itemCount: rooms.length,
                  itemBuilder: (context, index) {
                    final room = rooms[index];
                    final name = room["name"] ?? room.id;
                    final status = room["status"] ?? "Unknown";
                    final lastUpdated = room["last_updated"] != null
                        ? (room["last_updated"] as Timestamp).toDate()
                        : null;

                    return ListTile(
                      leading: Icon(
                        status == "Vacant" ? Icons.check_circle : Icons.cancel,
                        color: status == "Vacant" ? Colors.green : Colors.red,
                      ),
                      title: Text(name),
                      subtitle: Text(
                        "Status: $status" +
                            (lastUpdated != null ? "\nLast updated: $lastUpdated" : ""),
                      ),
                    );
                  },
                );
              },
            ),
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: _addClassroomDialog,
        child: const Icon(Icons.add),
        backgroundColor: Colors.indigo,
      ),
    );
  }
}
