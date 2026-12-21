using System;
using UnityEditor;
using UnityEngine;

namespace Studio.Reference.Editor
{
    [CustomEditor(typeof(MissionDefinition))]
    public sealed class MissionInspector : UnityEditor.Editor
    {
        public override void OnInspectorGUI()
        {
            DrawDefaultInspector();
            if (!GUILayout.Button("Validate checkpoints")) return;
            var mission = (MissionDefinition)target;
            try
            {
                var run = mission.Begin();
                EditorUtility.DisplayDialog("Valid checkpoint IDs", run.Remaining.ToString(), "OK");
            }
            catch (ArgumentException)
            {
                EditorUtility.DisplayDialog("Invalid mission", "Assign at least one nonempty unique ID. Check whitespace and duplicates.", "OK");
            }
        }
    }
}
