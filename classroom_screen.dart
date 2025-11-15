import 'package:flutter/material.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import '../widgets/classroom_tile.dart';

class ClassroomScreen extends StatefulWidget {
  final int departmentId;
  final String departmentName;

  ClassroomScreen({required this.departmentId, required this.departmentName});

  @override
  _ClassroomScreenState createState() => _ClassroomScreenState();
}

class _ClassroomScreenState extends State<ClassroomScreen> {
  final supabase = Supabase.instance.client;
  List classrooms = [];
  String filter = 'all';
  late RealtimeSubscription subscription;

  @override
  void initState() {
    super.initState();
    fetchClassrooms();
    setupRealtime();
  }

  void fetchClassrooms() async {
    final response = await supabase
        .from('classrooms')
        .select()
        .eq('department_id', widget.departmentId)
        .execute();
    if (response.error == null) {
      setState(() {
        classrooms = response.data;
      });
    }
  }

  void setupRealtime() {
    subscription = supabase
        .from('classrooms')
        .on(SupabaseEventTypes.update, (payload) {
      if (payload.newRecord['department_id'] == widget.departmentId) {
        fetchClassrooms();
      }
    }).subscribe();
  }

  @override
  void dispose() {
    supabase.removeSubscription(subscription);
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    List filtered = classrooms.where((cls) {
      if (filter == 'all') return true;
      return cls['status'] == filter;
    }).toList();

    return Scaffold(
      appBar: AppBar(title: Text('${widget.departmentName} Classrooms')),
      body: Column(
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children: [
              ElevatedButton(onPressed: () => setState(() => filter = 'all'), child: Text('All')),
              ElevatedButton(onPressed: () => setState(() => filter = 'vacant'), child: Text('Vacant')),
              ElevatedButton(onPressed: () => setState(() => filter = 'occupied'), child: Text('Occupied')),
            ],
          ),
          Expanded(
            child: GridView.builder(
              padding: EdgeInsets.all(10),
              itemCount: filtered.length,
              gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
                  crossAxisCount: 2, childAspectRatio: 3/2, crossAxisSpacing: 10, mainAxisSpacing: 10),
              itemBuilder: (context, index) {
                final cls = filtered[index];
                return ClassroomTile(name: cls['name'], status: cls['status']);
              },
            ),
          ),
        ],
      ),
    );
  }
}
