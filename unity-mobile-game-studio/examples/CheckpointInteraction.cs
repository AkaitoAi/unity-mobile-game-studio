using UnityEngine;

namespace Studio.Reference
{
    public sealed class CheckpointInteraction : MonoBehaviour
    {
        [SerializeField] private CheckpointRun run = null;
        [SerializeField] private string checkpointId = "";
        [SerializeField] private Transform participant = null;
        [SerializeField, Min(0f)] private float radius = 2f;

        public void Interact()
        {
            if (!isActiveAndEnabled || run == null || participant == null) return;
            if ((participant.position - transform.position).sqrMagnitude <= radius * radius)
                run.Visit(checkpointId);
        }
    }
}
