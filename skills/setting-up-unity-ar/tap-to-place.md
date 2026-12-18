# Tap-to-place example (AR Foundation + Input System)

Attach to the XR Origin (Mobile AR) next to the AR Raycast Manager. Written for
AR Foundation 6.x and the Input System package; compile it in the user's
project before relying on it, because APIs shift between versions.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem.EnhancedTouch;
using UnityEngine.XR.ARFoundation;
using UnityEngine.XR.ARSubsystems;
using Touch = UnityEngine.InputSystem.EnhancedTouch.Touch;
using TouchPhase = UnityEngine.InputSystem.TouchPhase;

[RequireComponent(typeof(ARRaycastManager))]
public class TapToPlace : MonoBehaviour
{
    [SerializeField] GameObject prefab;

    static readonly List<ARRaycastHit> s_Hits = new();
    ARRaycastManager m_RaycastManager;
    GameObject m_Placed;

    void Awake() => m_RaycastManager = GetComponent<ARRaycastManager>();
    void OnEnable() => EnhancedTouchSupport.Enable();
    void OnDisable() => EnhancedTouchSupport.Disable();

    void Update()
    {
        if (Touch.activeTouches.Count == 0) return;
        var touch = Touch.activeTouches[0];
        if (touch.phase != TouchPhase.Began) return;

        // Ignore taps on UI buttons.
        if (EventSystem.current != null &&
            EventSystem.current.IsPointerOverGameObject(touch.touchId)) return;

        if (!m_RaycastManager.Raycast(touch.screenPosition, s_Hits,
                TrackableType.PlaneWithinPolygon)) return;

        Pose pose = s_Hits[0].pose;
        if (m_Placed == null)
            m_Placed = Instantiate(prefab, pose.position, pose.rotation);
        else
            m_Placed.transform.SetPositionAndRotation(pose.position, pose.rotation);
    }
}
```

Next steps when the object must stay put over time: attach it to an anchor
created through the AR Anchor Manager instead of placing it in world space.
