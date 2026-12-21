using UnityEngine;

namespace Studio.Reference
{
    [CreateAssetMenu(menuName = "Studio/Checkpoint Mission")]
    public sealed class MissionDefinition : ScriptableObject
    {
        [SerializeField] private string[] checkpointIds = new string[0];
        public Checkpoints Begin() => new Checkpoints(checkpointIds);
    }
}
