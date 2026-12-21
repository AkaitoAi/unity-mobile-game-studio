using System;
using System.Collections.Generic;
using System.Threading;
using System.Threading.Tasks;

namespace Studio.Reference
{
    public enum SeatState { OnFoot, Entering, Driving }

    public sealed class Seat
    {
        public SeatState State { get; private set; }

        public bool TryTransition(SeatState target)
        {
            bool valid = State == SeatState.OnFoot
                ? target == SeatState.Entering
                : target == SeatState.OnFoot || State == SeatState.Entering && target == SeatState.Driving;
            if (valid) State = target;
            return valid;
        }
    }

    public sealed class Checkpoints
    {
        private readonly HashSet<string> remaining;
        public int Remaining => remaining.Count;

        public Checkpoints(IEnumerable<string> ids)
        {
            remaining = new HashSet<string>(StringComparer.Ordinal);
            foreach (string id in ids)
                if (string.IsNullOrWhiteSpace(id) || !remaining.Add(id))
                    throw new ArgumentException(nameof(ids));
            if (remaining.Count == 0) throw new ArgumentException(nameof(ids));
        }

        public bool VisitAndCheckCompletion(string id)
        {
            return remaining.Remove(id) && remaining.Count == 0;
        }
    }

    public interface IDamageable
    {
        bool TryDamage(int amount);
    }

    public sealed class Health : IDamageable
    {
        public event Action<int> Changed;
        public int Current { get; private set; }

        public Health(int maximum)
        {
            if (maximum <= 0) throw new ArgumentOutOfRangeException(nameof(maximum));
            Current = maximum;
        }

        public bool TryDamage(int amount)
        {
            if (amount <= 0 || Current == 0) return false;
            Current = Math.Max(0, Current - amount);
            Action<int> publish = Changed;
            if (publish != null) publish(Current);
            return true;
        }
    }

    public sealed class PauseHolds
    {
        private readonly Action<bool> apply;
        private int count;
        public bool Held => count > 0;

        public PauseHolds(Action<bool> applyState)
        {
            apply = applyState ?? throw new ArgumentNullException(nameof(applyState));
        }

        public IDisposable Acquire()
        {
            var token = new Hold(this);
            count++;
            if (count == 1) apply(true);
            return token;
        }

        private sealed class Hold : IDisposable
        {
            private PauseHolds owner;
            public Hold(PauseHolds value) { owner = value; }
            public void Dispose()
            {
                PauseHolds target = owner;
                if (target == null) return;
                owner = null;
                target.count--;
                if (!target.Held) target.apply(false);
            }
        }
    }

    public sealed class Pool<T> where T : class
    {
        private readonly Stack<T> idle = new Stack<T>();
        private readonly HashSet<T> active = new HashSet<T>();
        private readonly Func<T> factory;
        private readonly Action<T> reset;
        private readonly int capacity;

        public Pool(int limit, Func<T> create, Action<T> clear)
        {
            if (limit < 1) throw new ArgumentOutOfRangeException(nameof(limit));
            capacity = limit;
            factory = create ?? throw new ArgumentNullException(nameof(create));
            reset = clear ?? throw new ArgumentNullException(nameof(clear));
        }

        public bool TryRent(out T value)
        {
            value = null;
            if (active.Count >= capacity) return false;
            value = idle.Count == 0 ? factory() : idle.Pop();
            if (value == null || !active.Add(value)) throw new InvalidOperationException();
            return true;
        }

        public bool Return(T value)
        {
            if (!active.Remove(value)) return false;
            reset(value);
            idle.Push(value);
            return true;
        }
    }

    public sealed class LatestRequest
    {
        private CancellationTokenSource current;

        public void Cancel()
        {
            var previous = current;
            current = null;
            if (previous != null) previous.Cancel();
        }

        public async Task<bool> Run<T>(Func<CancellationToken, Task<T>> produce, Action<T> consume)
        {
            using (var source = new CancellationTokenSource())
            {
                var previous = current;
                current = source;
                try
                {
                    if (previous != null) previous.Cancel();
                    source.Token.ThrowIfCancellationRequested();
                    T result = await produce(source.Token);
                    if (current != source || source.IsCancellationRequested) return false;
                    consume(result);
                    return true;
                }
                catch (OperationCanceledException) when (source.IsCancellationRequested)
                {
                    return false;
                }
                finally
                {
                    if (current == source) current = null;
                }
            }
        }
    }

    [Serializable]
    public sealed class Progress
    {
        public int version;
        public int level;
        public int cleared;

        public Progress Upgrade()
        {
            if (version == 1 && level >= 1)
                return new Progress { version = 2, cleared = level - 1 };
            if (version == 2 && cleared >= 0)
                return new Progress { version = 2, cleared = cleared };
            throw new InvalidOperationException("Unsupported save");
        }
    }
}
