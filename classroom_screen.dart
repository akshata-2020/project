import 'package:flutter/material.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import '../widgets/classroom_tile.dart';

class ClassroomScreen extends StatefulWidget {
  final int departmentId;
  final String departmentName;

  ClassroomScreen({
    required this.departmentId,
    required this.departmentName,
  });

  @override
  _ClassroomScreenState createState() => _ClassroomScreenState();
}

class _ClassroomScreenState extends State<ClassroomScreen> {
  final supabase = Supabase.instance.client;

  List classrooms = [];
  String filter = 'all';

  RealtimeChannel? channel;

  @override
  void initState() {
    super.initState();
    fetchClassrooms();
    setupRealtime();
  }

  /// Fetch classrooms for department
  Future<void> fetchClassrooms() async {
    try {
      final data = await supabase
          .from('classrooms')
          .select()
          .eq('department_id', widget.departmentId);

      setState(() {
        classrooms = data;
      });
    } catch (e) {
      print("Error fetching classrooms: $e");
    }
  }

  /// Realtime updates for classroom status
  void setupRealtime() {
    channel = supabase.channel('classroom_updates')
  ..onPostgresChanges(
    event: PostgresChangeEvent.update,
    schema: 'public',
    table: 'classrooms',
    callback: (payload) {
      final updated = payload.newRecord;
      if (updated['department_id'] == widget.departmentId) {
        fetchClassrooms();
      }
    },
  )
  .subscribe();

  }

  @override
  void dispose() {
    if (channel != null) {
      supabase.removeChannel(channel!);
    }
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    List filtered = classrooms.where((cls) {
      if (filter == 'all') return true;
      return cls['status'] == filter;
    }).toList();

    return Scaffold(
      appBar: AppBar(
        title: Text('${widget.departmentName} Classrooms'),
      ),
      body: Column(
        children: [
          const SizedBox(height: 10),

          /// Filter buttons
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children: [
              FilterButton(
                title: "All",
                selected: filter == 'all',
                onTap: () => setState(() => filter = 'all'),
              ),
              FilterButton(
                title: "Vacant",
                selected: filter == 'vacant',
                onTap: () => setState(() => filter = 'vacant'),
              ),
              FilterButton(
                title: "Occupied",
                selected: filter == 'occupied',
                onTap: () => setState(() => filter = 'occupied'),
              ),
            ],
          ),

          const SizedBox(height: 10),

          /// Grid of classrooms
          Expanded(
            child: GridView.builder(
              padding: const EdgeInsets.all(10),
              itemCount: filtered.length,
              gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                crossAxisCount: 2, 
                childAspectRatio: 3 / 2,
                crossAxisSpacing: 10,
                mainAxisSpacing: 10,
              ),
              itemBuilder: (context, index) {
                final cls = filtered[index];

                return ClassroomTile(
                  name: cls['name'],
                  status: cls['status'],
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}

/// Small reusable button widget
class FilterButton extends StatelessWidget {
  final String title;
  final bool selected;
  final VoidCallback onTap;

  const FilterButton({
    required this.title,
    required this.selected,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      style: ElevatedButton.styleFrom(
        backgroundColor: selected ? Colors.blue : Colors.grey,
      ),
      onPressed: onTap,
      child: Text(title),
    );
  }
}
