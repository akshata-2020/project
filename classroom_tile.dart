import 'package:flutter/material.dart';

class ClassroomTile extends StatelessWidget {
  final String name;
  final String status;

  ClassroomTile({required this.name, required this.status});

  @override
  Widget build(BuildContext context) {
    Color color = status == 'vacant' ? Colors.green : Colors.red;

    return Container(
      alignment: Alignment.center,
      decoration: BoxDecoration(color: color, borderRadius: BorderRadius.circular(10)),
      child: Text(
        '$name\n$status'.toUpperCase(),
        style: TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold),
        textAlign: TextAlign.center,
      ),
    );
  }
}
