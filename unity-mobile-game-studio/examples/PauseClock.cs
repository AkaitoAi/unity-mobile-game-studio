using System;
using UnityEngine;

namespace Studio.Reference
{
    public sealed class PauseClock : MonoBehaviour
    {
        private PauseHolds holds;
        private float baseScale;
        private bool baseAudio;
        private bool closed;

        private void Awake()
        {
            baseScale = Time.timeScale;
            baseAudio = AudioListener.pause;
            holds = new PauseHolds(Apply);
        }

        public IDisposable Acquire()
        {
            if (closed || holds == null) throw new InvalidOperationException();
            return holds.Acquire();
        }

        public void SetBase(float scale, bool mute)
        {
            if (!(scale >= 0f) || float.IsInfinity(scale)) throw new ArgumentOutOfRangeException(nameof(scale));
            baseScale = scale;
            baseAudio = mute;
            Apply(holds.Held);
        }

        private void Apply(bool held)
        {
            if (closed) return;
            Time.timeScale = held ? 0f : baseScale;
            AudioListener.pause = held || baseAudio;
        }

        private void OnDestroy()
        {
            if (holds != null && holds.Held) Apply(false);
            closed = true;
        }
    }
}
