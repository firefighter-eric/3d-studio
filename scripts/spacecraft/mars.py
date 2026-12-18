"""2015 Dragon to Mars concept, as depicted on four partially compressed struts."""


def mars_dragon(root):
    body = node("mars-capsule", root)
    early_sidewall(body, True)
    early_panels(body)
    pod_set(body)
    landing_gear(root, body)
    early_markings(body)
