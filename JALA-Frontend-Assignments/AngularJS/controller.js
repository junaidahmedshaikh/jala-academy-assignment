// AngularJS controller injected into module
app.controller("ExternalController", function($scope) {
    $scope.message = "Hello from external Controller!";
    $scope.status = "Directives loaded successfully.";
});

// Custom Directive
app.directive("jalaBanner", function() {
    return {
        template: "<div style='background: #1a73e8; color: white; padding: 15px; border-radius: 6px; font-weight: bold;'>Welcome to the External JALA Custom Directive Banner!</div>"
    };
});
