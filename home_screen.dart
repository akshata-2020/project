import 'package:flutter/material.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import 'classroom_screen.dart';

class HomeScreen extends StatefulWidget {
  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final supabase = Supabase.instance.client;
  List departments = [];

  @override
  void initState() {
    super.initState();
    fetchDepartments();
  }

  void fetchDepartments() async {
    final response = await supabase.from('departments').select().execute();
    if (response.error == null) {
      setState(() {
        departments = response.data;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Departments')),
      body: GridView.builder(
        padding: EdgeInsets.all(10),
        itemCount: departments.length,
        gridDelegate:
            SliverGridDelegateWithFixedCrossAxisCount(crossAxisCount: 2, childAspectRatio: 3/2, crossAxisSpacing: 10, mainAxisSpacing: 10),
        itemBuilder: (context, index) {
          final dept = departments[index];
          return GestureDetector(
            onTap: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (_) => ClassroomScreen(departmentId: dept['id'], departmentName: dept['name']),
                ),
              );
            },
            child: Container(
              alignment: Alignment.center,
              decoration: BoxDecoration(color: Colors.blue, borderRadius: BorderRadius.circular(10)),
              child: Text(
                dept['name'],
                style: TextStyle(color: Colors.white, fontSize: 20, fontWeight: FontWeight.bold),
              ),
            ),
          );
        },
      ),
    );
  }
}
