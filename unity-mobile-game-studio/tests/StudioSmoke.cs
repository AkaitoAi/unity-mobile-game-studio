using System;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using Studio.Reference;
using Studio.Reference.Checks;

[InitializeOnLoad]
public static class StudioSmoke
{
    private const string Pending = "StudioSmoke.Pending";

    static StudioSmoke()
    {
        EditorApplication.update += Watch;
    }

    public static void Begin()
    {
        if (!Application.isBatchMode || !System.IO.File.Exists("StudioSmoke.fixture"))
            throw new InvalidOperationException("Isolated fixture only");
        EditorApplication.delayCall += Prepare;
    }

    private static void Prepare()
    {
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        var panel = new GameObject("Panel", typeof(CanvasGroup)).AddComponent<PanelFade>();
        var runner = new GameObject("Runner").AddComponent<PanelSmoke>();
        var serialized = new SerializedObject(runner);
        serialized.FindProperty("panel").objectReferenceValue = panel;
        serialized.ApplyModifiedPropertiesWithoutUndo();
        new GameObject("Pause").AddComponent<PauseClock>();
        if (!EditorSceneManager.SaveScene(scene, "Assets/Smoke.unity"))
            throw new InvalidOperationException("Failed to save fixture");
        SessionState.SetBool(Pending, true);
        SessionState.SetFloat("Deadline", (float)EditorApplication.timeSinceStartup + 60f);
        EditorApplication.EnterPlaymode();
    }

    private static void Watch()
    {
        if (SessionState.GetBool("StudioSmoke.Leaving", false) && !EditorApplication.isPlayingOrWillChangePlaymode)
        {
            SessionState.SetBool("StudioSmoke.Leaving", false);
            EditorApplication.Exit(SessionState.GetInt("StudioSmoke.Status", 9));
            return;
        }
        if (!SessionState.GetBool(Pending, false)) return;
        if (EditorApplication.timeSinceStartup > SessionState.GetFloat("Deadline", 0f))
        {
            Finish(5, "timeout");
            return;
        }
        if (!EditorApplication.isPlaying) return;
        var runner = GameObject.Find("Runner");
        if (runner == null || !runner.GetComponent<PanelSmoke>().Passed) return;
        var clock = GameObject.Find("Pause").GetComponent<PauseClock>();
        clock.SetBase(0.5f, false);
        var first = clock.Acquire();
        var second = clock.Acquire();
        first.Dispose();
        if (Time.timeScale != 0f || !AudioListener.pause)
        {
            Finish(6, "lost nested hold");
            return;
        }
        second.Dispose();
        if (Time.timeScale != 0.5f || AudioListener.pause)
        {
            Finish(7, "incorrect restore");
            return;
        }
        clock.SetBase(1f, false);
        Finish(0, "panel and nested pause passed");
    }

    private static void Finish(int code, string result)
    {
        SessionState.SetBool(Pending, false);
        System.IO.File.WriteAllText("result.txt", result);
        SessionState.SetInt("StudioSmoke.Status", code);
        SessionState.SetBool("StudioSmoke.Leaving", true);
        if (EditorApplication.isPlaying) EditorApplication.ExitPlaymode();
        else EditorApplication.Exit(code);
    }
}
