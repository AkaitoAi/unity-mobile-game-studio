using System.Collections.Generic;
using System.Text;
using UnityEditor;
using UnityEngine;

namespace Studio.Reference.Editor
{
    public static class SelectionAudit
    {
        [MenuItem("Tools/Studio/Audit selected hierarchy")]
        private static void Inspect()
        {
            if (EditorApplication.isPlayingOrWillChangePlaymode || EditorApplication.isCompiling)
            {
                EditorUtility.DisplayDialog("Unavailable", "Wait for stable Edit Mode.", "OK");
                return;
            }

            var report = new StringBuilder();
            var visited = new HashSet<Transform>();
            foreach (var root in Selection.gameObjects)
            {
                if (root == null) continue;
                foreach (var node in root.GetComponentsInChildren<Transform>(true))
                {
                    if (!visited.Add(node)) continue;
                    string path = HierarchyPath(node);
                    foreach (var component in node.GetComponents<Component>())
                    {
                        if (component == null)
                        {
                            report.AppendLine(path + " | missing script");
                            continue;
                        }
                        using (var serialized = new SerializedObject(component))
                        {
                            var field = serialized.GetIterator();
                            var managed = new HashSet<long>();
                            bool descend = true;
                            while (field.Next(descend))
                            {
                                descend = field.propertyType != SerializedPropertyType.String &&
                                    (field.propertyType != SerializedPropertyType.ManagedReference || managed.Add(field.managedReferenceId));
                                if (field.propertyType != SerializedPropertyType.ObjectReference) continue;
                                if (field.objectReferenceValue != null) continue;
#if UNITY_6000_4_OR_NEWER
                                bool broken = !field.objectReferenceEntityIdValue.Equals(default(EntityId));
#else
                                bool broken = field.objectReferenceInstanceIDValue != 0;
#endif
                                bool eventTarget = field.propertyPath.EndsWith(".m_Target") &&
                                    field.propertyPath.Contains(".m_PersistentCalls.m_Calls.");
                                if (!broken && !eventTarget) continue;
                                report.AppendLine(path + " | " + component.GetType().FullName + " | " +
                                    field.propertyPath + (broken ? " | unresolved" : " | review event target"));
                            }
                        }
                    }
                }
            }
            Debug.Log("Inspected " + visited.Count + " objects. Review candidates only.\n" + report);
        }

        private static string HierarchyPath(Transform node)
        {
            var parts = new Stack<string>();
            for (var t = node; t != null; t = t.parent)
                parts.Push(t.name + "[" + t.GetSiblingIndex() + "]");
            return string.Join("/", parts);
        }
    }
}

