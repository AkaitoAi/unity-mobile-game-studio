using System;
using UnityEditor;
using UnityEngine;

namespace Studio.Reference.Editor
{
    public sealed class MissionWindow : EditorWindow
    {
        private MissionDefinition selected;
        private string result = "";

        [MenuItem("Tools/Studio/Mission Check")]
        private static void Open()
        {
            GetWindow<MissionWindow>("Mission Check");
        }

        private void OnGUI()
        {
            EditorGUI.BeginChangeCheck();
            selected = (MissionDefinition)EditorGUILayout.ObjectField("Mission", selected, typeof(MissionDefinition), false);
            if (EditorGUI.EndChangeCheck()) result = "";
            using (new EditorGUI.DisabledScope(selected == null))
            {
                if (GUILayout.Button("Check IDs"))
                {
                    try { result = "Valid checkpoints " + selected.Begin().Remaining; }
                    catch (ArgumentException) { result = "Empty, blank or duplicate IDs"; }
                }
            }
            EditorGUILayout.LabelField(result);
        }
    }
}
