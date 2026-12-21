using UnityEngine;

namespace Studio.Reference
{
    [CreateAssetMenu(menuName = "Studio/Speed Profile")]
    public sealed class SpeedProfile : ScriptableObject
    {
        [SerializeField, Min(0.01f)] private float seconds = 0.5f;
        [SerializeField, Min(0.01f)] private float topSpeed = 5f;
        [SerializeField] private bool smooth = true;

        public SpeedRamp Create()
        {
            ISpeedCurve strategy = smooth ? (ISpeedCurve)new SmoothCurve() : new LinearCurve();
            return new SpeedRamp(strategy, seconds, topSpeed);
        }
    }
}
