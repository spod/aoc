const std = @import("std");

const day = "day02";

const roygbv = "roygbv";

fn val(c: u8) i8 {
    for 
    if (roygbv.has(c)) {
        return roygbv.get(c);
    }
    return -1;
}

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

    std.debug.print("r: {any}", val('r'));

    // TODO solutions
    const pa_result = "TODO";
    const pb_result = "TODO";

    // print results
    std.debug.print("partA: {s}\n", .{pa_result});
    std.debug.print("partB: {s}\n", .{pb_result});
}
