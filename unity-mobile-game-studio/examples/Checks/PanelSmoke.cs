using System;
using System.Collections;
using UnityEngine;

namespace Studio.Reference.Checks
{
    public sealed class PanelSmoke : MonoBehaviour
    {
        [SerializeField] private PanelFade panel = null;
        [SerializeField, Min(0.1f)] private float timeout = 2f;
        public bool Passed { get; private set; }

        private IEnumerator Start()
        {
            if (panel == null) throw new InvalidOperationException("Missing panel");
            var group = panel.GetComponent<CanvasGroup>();
            panel.Show(true);
            yield return null;
            panel.Show(false);
            panel.Show(true);
            yield return Settle();
            if (!group.interactable || !group.blocksRaycasts || group.alpha != 1f)
                throw new InvalidOperationException("Open state failed");
            panel.Show(false);
            yield return Settle();
            if (group.interactable || group.blocksRaycasts || group.alpha != 0f || !panel.gameObject.activeInHierarchy)
                throw new InvalidOperationException("Closed state failed");
            Passed = true;
        }

        private IEnumerator Settle()
        {
            float deadline = Time.realtimeSinceStartup + timeout;
            while (panel.enabled && Time.realtimeSinceStartup < deadline) yield return null;
            if (panel.enabled) throw new TimeoutException();
        }

        private void OnDisable()
        {
            StopAllCoroutines();
        }
    }
}
