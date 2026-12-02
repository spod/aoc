const std = @import("std");

const day = "day0N";

pub fn main() !void {
    var arena: std.heap.ArenaAllocator = .init(std.heap.page_allocator);
    defer arena.deinit();
    // const allocator = arena.allocator();

    // load input and iterate through it line by line
    const input = @embedFile("inputs/" ++ day);
    var lines = std.mem.splitAny(u8, input, "\n");
    while (lines.next()) |line| {
        // TODO parse line
        std.debug.print("line: '{s}'\n", .{line});
    }

    // TODO solutions
    const pa_result = "TODO";
    const pb_result = "TODO";

    // print results
    std.debug.print("partA: {s}\n", .{pa_result});
    std.debug.print("partB: {s}\n", .{pb_result});
}
