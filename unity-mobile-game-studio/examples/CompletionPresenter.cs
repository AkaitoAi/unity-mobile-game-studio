using UnityEngine;

namespace Studio.Reference
{
    public sealed class CompletionPresenter : MonoBehaviour
    {
        [SerializeField] private CheckpointRun mission = null;
        [SerializeField] private PanelFade panel = null;
        private bool started;

        private void Start()
        {
            started = true;
            Bind();
        }

        private void OnEnable()
        {
            if (started) Bind();
        }

        private void OnDisable()
        {
            if (mission != null) mission.Completed -= Display;
        }

        private void Bind()
        {
            if (mission == null || panel == null || !mission.isActiveAndEnabled)
            {
                enabled = false;
                Debug.LogError("Assign an active mission and panel", this);
                return;
            }
            mission.Completed += Display;
            panel.Show(mission.Remaining == 0);
        }

        private void Display()
        {
            if (panel != null) panel.Show(true);
        }
    }
}
