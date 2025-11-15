import 'package:flutter/material.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import 'screens/home_screen.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();

  await Supabase.initialize(
    url: 'https://turvagbosgfqbyykgojq.supabase.co',
    anonKey: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR1cnZhZ2Jvc2dmcWJ5eWtnb2pxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMyMDYxNTksImV4cCI6MjA3ODc4MjE1OX0.P_J288DLAPbSog_tNdtVK63LhuRGcNyMX2EG57gVi0s',
  );

  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Classroom Vacancy App',
      theme: ThemeData(primarySwatch: Colors.blue),
      home: HomeScreen(),
    );
  }
}
