/* TraceMON observer event-name catalog. This module documents event names; it does not publish events. */
(function (root, factory) {
    if (typeof define === "function" && define.amd) {
        define([], factory);
    } else if (typeof module === "object" && module.exports) {
        module.exports = factory();
    } else {
        root.TraceMONEventNames = factory();
    }
}(this, function () {
    "use strict";
    return [
        "ready", "error", "loading",
        "view.ready", "view.graph:new", "view.graph:change",
        "view:probe-set", "view:max-hops",
        "view.traceroute:mousein", "view.traceroute:mouseout", "view.traceroute:click",
        "view.traceroute.search-results:change", "view.traceroute.search-results:new",
        "view.traceroute.search:new", "view.status:change",
        "view.animation:stop", "view.animation:start", "view.label-level:change",
        "view.time-selection:change", "view.current-instant:change",
        "model.ready", "model.host:new", "model.host:locating", "model.host:no-location",
        "model.host:change", "model.as:new", "model.as:change",
        "model.measurement:new", "model.measurement:removed",
        "model.history:new", "model.history:change"
    ];
}));
