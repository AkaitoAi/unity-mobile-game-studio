using System;
using UnityEngine;

namespace Studio.Reference
{
    public sealed class CheckpointRun : MonoBehaviour
    {
        [SerializeField] private MissionDefinition mission = null;
        private Checkpoints run;
        public event Action Completed;
        public int Remaining => run == null ? 0 : run.Remaining;

        private void Awake()
        {
            if (mission == null)
            {
                enabled = false;
                Debug.LogError("Assign a mission", this);
                return;
            }
            run = mission.Begin();
        }

        public void Visit(string id)
        {
            if (!isActiveAndEnabled || run == null || !run.VisitAndCheckCompletion(id)) return;
            Action publish = Completed;
            if (publish != null) publish();
        }
    }
}

