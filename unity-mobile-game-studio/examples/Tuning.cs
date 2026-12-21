using System;

namespace Studio.Reference
{
    public interface ISpeedCurve
    {
        float Sample(float progress);
    }

    public sealed class SmoothCurve : ISpeedCurve
    {
        public float Sample(float progress) => progress * progress * (3f - 2f * progress);
    }

    public sealed class LinearCurve : ISpeedCurve
    {
        public float Sample(float progress) => progress;
    }

    public sealed class SpeedRamp
    {
        private readonly ISpeedCurve curve;
        private readonly float duration;
        private readonly float maximum;
        private float elapsed;
        public float Current => maximum * curve.Sample(elapsed / duration);

        public SpeedRamp(ISpeedCurve response, float seconds, float topSpeed)
        {
            if (!(seconds > 0f) || float.IsInfinity(seconds)) throw new ArgumentOutOfRangeException(nameof(seconds));
            if (!(topSpeed > 0f) || float.IsInfinity(topSpeed)) throw new ArgumentOutOfRangeException(nameof(topSpeed));
            curve = response ?? throw new ArgumentNullException(nameof(response));
            duration = seconds;
            maximum = topSpeed;
        }

        public void Tick(float delta, bool held)
        {
            if (!(delta >= 0f) || float.IsInfinity(delta)) throw new ArgumentOutOfRangeException(nameof(delta));
            elapsed = Math.Min(duration, Math.Max(0f, elapsed + (held ? delta : -delta)));
        }
    }

    public sealed class Preferences
    {
        private float gain = 1f;
        public float Gain => gain;
        public event Action<float> Changed;

        public bool TrySet(float next)
        {
            if (!(next >= 0f && next <= 1f)) return false;
            if (next == gain) return true;
            gain = next;
            var listener = Changed;
            if (listener != null) listener(next);
            return true;
        }
    }
}
