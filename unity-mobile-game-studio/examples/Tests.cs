using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using Studio.Reference;

public static class RulesTest
{
    private static int count;
    private static void Check(bool condition)
    {
        count++;
        if (!condition) throw new Exception("Failed check " + count);
    }

    public static void Main()
    {
        var seat = new Seat();
        Check(!seat.TryTransition(SeatState.Driving));
        Check(seat.TryTransition(SeatState.Entering));
        Check(seat.TryTransition(SeatState.OnFoot));
        var mission = new Checkpoints(new[] { "A", "B" });
        Check(!mission.VisitAndCheckCompletion("B"));
        Check(!mission.VisitAndCheckCompletion("B"));
        Check(mission.VisitAndCheckCompletion("A"));
        Check(!mission.VisitAndCheckCompletion("A"));
        var health = new Health(40);
        int notifications = 0;
        health.Changed += hp => notifications++;
        Check(!health.TryDamage(-1));
        Check(health.TryDamage(int.MaxValue));
        Check(health.Current == 0 && !health.TryDamage(1) && notifications == 1);
        int changes = 0;
        var pause = new PauseHolds(held => changes++);
        var a = pause.Acquire();
        var b = pause.Acquire();
        a.Dispose();
        a.Dispose();
        Check(pause.Held && changes == 1);
        b.Dispose();
        Check(!pause.Held && changes == 2);
        var pool = new Pool<List<int>>(1, () => new List<int>(), x => x.Clear());
        Check(pool.TryRent(out var buffer));
        buffer.Add(3);
        Check(!pool.TryRent(out var other));
        Check(pool.Return(buffer) && !pool.Return(buffer));
        Check(pool.TryRent(out other) && other.Count == 0);
        var save = new Progress { version = 1, level = 8 };
        Check(save.Upgrade().Upgrade().cleared == 7 && save.version == 1);
        bool failed = false;
        try { new Progress { version = 3 }.Upgrade(); }
        catch (InvalidOperationException) { failed = true; }
        Check(failed);
        var request = new LatestRequest();
        var source = new TaskCompletionSource<int>();
        int rendered = 0;
        Task<bool> old = request.Run(token => source.Task, n => rendered = n);
        Task<bool> fresh = request.Run(token => Task.FromResult(9), n => rendered = n);
        source.SetResult(2);
        Check(fresh.Result && !old.Result && rendered == 9);
        var inputs = new InputContexts();
        int switches = 0;
        inputs.Changed += mode => switches++;
        inputs.SelectGameplay(InputMode.Driving);
        var menu = inputs.Push(InputMode.Menu);
        var scene = inputs.Push(InputMode.Cinematic);
        menu.Dispose();
        menu.Dispose();
        Check(inputs.Current == InputMode.Cinematic && switches == 3);
        inputs.SelectGameplay(InputMode.OnFoot);
        scene.Dispose();
        Check(inputs.Current == InputMode.OnFoot && switches == 4);
        var ramp = new SpeedRamp(new SmoothCurve(), 0.5f, 8f);
        ramp.Tick(0.25f, true);
        Check(ramp.Current == 4f);
        ramp.Tick(0f, false);
        Check(ramp.Current == 4f);
        ramp.Tick(2f, true);
        Check(ramp.Current == 8f);
        ramp.Tick(1f, false);
        Check(ramp.Current == 0f);
        var settings = new Preferences();
        int updated = 0;
        settings.Changed += value => updated++;
        Check(!settings.TrySet(float.NaN));
        Check(settings.TrySet(0.5f) && settings.TrySet(0.5f) && updated == 1);
        Console.WriteLine("Passed " + count);
    }
}
