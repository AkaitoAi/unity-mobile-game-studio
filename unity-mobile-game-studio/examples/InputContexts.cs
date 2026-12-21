using System;
using System.Collections.Generic;

namespace Studio.Reference
{
    public enum InputMode { OnFoot, Driving, Menu, Cinematic }

    public sealed class InputContexts
    {
        private readonly List<Entry> overlays = new List<Entry>();
        private InputMode gameplay;
        public event Action<InputMode> Changed;
        public InputMode Current => overlays.Count == 0 ? gameplay : overlays[overlays.Count - 1].Mode;

        public void SelectGameplay(InputMode next)
        {
            if (next != InputMode.Driving && next != InputMode.OnFoot)
                throw new ArgumentOutOfRangeException(nameof(next));
            var previous = Current;
            gameplay = next;
            Publish(previous);
        }

        public IDisposable Push(InputMode mode)
        {
            if (mode != InputMode.Menu && mode != InputMode.Cinematic)
                throw new ArgumentOutOfRangeException(nameof(mode));
            var previous = Current;
            var entry = new Entry(this, mode);
            overlays.Add(entry);
            Publish(previous);
            return entry;
        }

        private void Publish(InputMode previous)
        {
            var changed = Changed;
            if (Current != previous && changed != null) changed(Current);
        }

        private sealed class Entry : IDisposable
        {
            private InputContexts owner;
            public InputMode Mode { get; }
            public Entry(InputContexts source, InputMode mode)
            {
                owner = source;
                Mode = mode;
            }

            public void Dispose()
            {
                var target = owner;
                if (target == null) return;
                owner = null;
                var previous = target.Current;
                target.overlays.Remove(this);
                target.Publish(previous);
            }
        }
    }
}
