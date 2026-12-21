using UnityEngine;

namespace Studio.Reference
{
    [RequireComponent(typeof(CanvasGroup))]
    public sealed class PanelFade : MonoBehaviour
    {
        [SerializeField, Min(0.01f)] private float enter = 0.25f;
        [SerializeField, Min(0.01f)] private float exit = 0.18f;
        [SerializeField] private bool initiallyVisible = false;
        private CanvasGroup group;
        private bool open;
        private float phase;

        private void Awake()
        {
            group = GetComponent<CanvasGroup>();
            open = initiallyVisible;
            phase = open ? 1f : 0f;
            Render();
            enabled = false;
        }

        public void Show(bool visible)
        {
            open = visible;
            enabled = true;
            Render();
        }

        private void Update()
        {
            float target = open ? 1f : 0f;
            phase = Mathf.MoveTowards(phase, target, Time.unscaledDeltaTime / Mathf.Max(0.01f, open ? enter : exit));
            Render();
            if (phase == target) enabled = false;
        }

        private void Render()
        {
            group.alpha = Mathf.SmoothStep(0f, 1f, phase);
            group.interactable = open && phase >= 1f;
            group.blocksRaycasts = open || phase > 0f;
        }
    }
}

